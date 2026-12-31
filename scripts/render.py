"""Build one offline personal yearbook with Python 3.9+ and no external services."""
from pathlib import Path
import argparse
import base64
import html
import json
import math
import re
import xml.etree.ElementTree as ET

if __package__:
    from .words import is_content_word
else:
    from words import is_content_word

ASSETS = Path(__file__).resolve().parent.parent / 'assets'


def read(path):
    return path.read_text(encoding='utf-8-sig')


def js(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(',', ':')).replace('<', r'\u003c').replace('>', r'\u003e').replace('&', r'\u0026')


def check(cond, message):
    if not cond:
        raise ValueError(message)


def text_fields(obj, required, optional=''):
    check(isinstance(obj, dict), 'Expected object with ' + required)
    result = {}
    for key in (required + ' ' + optional).split():
        value = obj.get(key)
        if key in required.split() or value is not None:
            check(isinstance(value, str) and value.strip(), 'Missing or empty text field: ' + key)
            result[key] = value.strip()
    return result


def path_d(d):
    check(isinstance(d, str) and re.fullmatch(r'\s*[Mm][MmLlZzCcHhVvAaQqSsTt0-9Ee., +\s-]+', d), 'Expected SVG path data')
    return d


def artwork(fragment):
    # Only declarative shapes. No links, arbitrary HTML, style or executable attributes.
    check(len(fragment) < 160000 and '<!' not in fragment and '<?' not in fragment, 'Unsupported markup')
    root = ET.fromstring('<svg>' + fragment + '</svg>')
    check(len(root) and not (root.text or '').strip(), 'Empty illustration or text outside an SVG element')
    tags = 'g path rect circle ellipse polygon polyline line text'.split()
    attrs = ('d fill stroke stroke-width stroke-linecap stroke-linejoin stroke-dasharray '
             'stroke-dashoffset opacity stroke-opacity fill-opacity fill-rule transform points '
             'x y x1 y1 x2 y2 cx cy r rx ry width height font-size font-weight text-anchor class').split()
    for node in root.iter():
        if node is root:
            continue
        check(node.tag in tags, 'Unexpected SVG element: ' + node.tag)
        check(not (node.tail or '').strip() and (node.tag == 'text' or not (node.text or '').strip()), 'Use <text> for labels')
        for k, v in node.attrib.items():
            check(k in attrs and not re.search(r'url|[:\\#]//|[<>\\&;]', v, re.I), 'Unexpected SVG attribute: ' + k)
            if k == 'class':
                check(v in ('drift', 'revolve', 'glint'), 'Unknown motion class')
            if k in ('stroke','fill'):
                check(re.fullmatch(r'#[0-9a-fA-F]{3,8}|none|transparent|white|black',v),'Use hex colors')
            if k == 'd':
                path_d(v)
    return ''.join(ET.tostring(child, encoding='unicode') for child in root)


def topic_page(data, chat_count):
    check('topics' in data, 'Review the three most discussed fields. Supply topics per references/format.en.md, or null only if no safe field is known.')
    source = data['topics']
    if source is None:
        return None
    page = text_fields(source, 'mode basis')
    ranked = page['mode'] == 'ranked'
    check(ranked or page['mode'] == 'observed', 'topics.mode must be ranked or observed')
    items = source.get('items')
    check(isinstance(items, list) and items, 'Supply all eligible topics.items')
    rows, names = [], set()
    for entry in items:
        row = text_fields(entry, 'name')
        key = row['name'].casefold()
        check(key not in names, 'Merge duplicate topic names before counting')
        names.add(key)
        if ranked:
            n = entry.get('count')
            check(type(n) is int and n > 0, 'Each ranked topic needs a positive distinct-chat count')
            row['count'] = n
        else:
            check('count' not in entry, 'Observed topics cannot carry counts')
        rows.append(row)
    if ranked:
        total, excluded = source.get('total'), source.get('excluded', 0)
        check(type(total) is int and 0 < total <= 9007199254740991 and type(excluded) is int and excluded >= 0,
              'Supply a positive topics.total and a nonnegative excluded count')
        check(chat_count is None or total == chat_count, 'topics.total must match counts[1] for this period')
        check(sum(r['count'] for r in rows) + excluded == total, 'Classify each distinct chat once. Include all fields and excluded chats.')
        rows.sort(key=lambda r: -r['count'])
        page['total'] = total
        if len(rows) > 3:
            page['extraTies'] = sum(r['count'] == rows[2]['count'] for r in rows[3:])
        for index, row in enumerate(rows[:3]):
            row['rank'] = rows[index-1]['rank'] if index and rows[index-1]['count'] == row['count'] else index+1
    else:
        check(len(rows) <= 3 and 'total' not in source, 'Select up to three observed fields without a total')
    page['items'] = rows[:3]
    return page


def validate(data):
    b = text_fields(data, 'lang opening basis summary', 'sourceTitle nickname farewell recipient')
    check(re.fullmatch('[a-zA-Z]{2,8}(-[a-zA-Z0-9]{1,8})*', b['lang']), 'Use a language tag')
    check(type(data.get('year')) is int and 1000 <= data['year'] <= 9999, 'year must be YYYY')
    b['year'] = data['year']
    voice = data.get('voice')
    check(isinstance(voice, dict) and {'phrase', 'word'} <= voice.keys(),
          'Review both voice.phrase and voice.word before rendering. See references/format.en.md. Use null only after checking the available evidence for that field.')
    v = b['voice'] = {}
    for field, kinds in [('phrase', ('recurring', 'quote')), ('word', ('top', 'tied', 'keyword'))]:
        entry = voice[field]
        if entry is None:
            v[field] = None
            continue
        item = text_fields(entry, 'kind text')
        if field == 'word':
            check(is_content_word(item['text']),
                  'voice.word must be a meaningful content word. Filter stop words and recount, or use null if no grounded choice remains.')
        check(item['kind'] in kinds, 'Invalid voice.' + field + ' kind. Choose from ' + ', '.join(kinds))
        v[field] = item
    if v['phrase'] or v['word']:
        v.update(text_fields(voice, 'basis', 'line'))
    counts = data.get('counts') or [None]*3
    check(isinstance(counts,list) and len(counts)==3, 'counts must be [days, chats, images]')
    for value in counts:
        check(value is None or (type(value) is int and 0 <= value <= 9007199254740991),'Invalid count')
    if any(x is not None for x in counts):
        check(counts[0] is None or counts[0]<=366, 'Invalid day count')
        b.update(text_fields(data, 'countBasis'))
        b['counts'] = counts
    b['topics'] = topic_page(data, counts[1])
    if data.get('tokens') is not None:
        t = text_fields(data['tokens'], 'value basis', 'line')
        check(re.search(r'\d',t['value']) and len(t['value'])<=36, 'Expected a displayed cumulative quantity')
        b['tokens'] = t
    b['stories'] = []
    for story in data.get('stories', []):
        obj = text_fields(story, 'tab kicker title body basis', 'accent next sourceTitle kind effect wash')
        check(obj.get('kind','art') in ['art','tree','eye'], 'Unknown story type')
        if 'wash' in obj:
            check(re.fullmatch(r'#[a-fA-F0-9]{6}', obj['wash']), 'Expected #rrggbb')
        if obj.get('kind','art') == 'art':
            obj.update(text_fields(story,'art alt','after touch reveal'))
            check('after' not in obj or 'reveal' in obj, 'Include reveal copy with an alternate image')
            for key in ('art','after'):
                if key in obj:
                    obj[key] = artwork(obj[key])
        b['stories'].append(obj)
    check(isinstance(data.get('letter'),list) and data['letter'] and all(isinstance(p,str) and p.strip() for p in data['letter']), 'Expected letter paragraphs')
    # New books contain body paragraphs only. Drop a standalone legacy greeting.
    paras = [p.strip() for p in data['letter']]
    if len(paras) > 1 and re.fullmatch(r'(?:嗨|你好|你好呀|亲爱的你|To [^，。\n,]{1,48}|Dear [^,\n]{1,48}|Hello|Hi)[,，！!：:]?', paras[0], re.I):
        paras.pop(0)
    b['letter'] = paras
    a = b['award'] = text_fields(data.get('award'), 'title alias line basis mark')
    path_d(a['mark'])
    design = data.get('avatar')
    avatar = b['avatar'] = text_fields(design,'coat trim skin hair')
    for color in avatar.values():
        check(re.fullmatch(r'#[0-9a-fA-F]{6}',color),'Expected #rrggbb')
    for key in ('glasses','phones'):
        avatar[key] = design.get(key) is True
    prop = design.get('prop')
    if prop != 'pencil':
        check(isinstance(prop,list) and 1<=len(prop)<=40,'Supply 1 to 40 primitives for the personal object')
        for part in prop:
            check(isinstance(part,list) and len(part) in (8,9) and part[0] in ('box','ball','ring'),'Malformed primitive')
            check(part[1] in ('coat','trim','white','hair','gold','black') or re.fullmatch('#[0-9a-fA-F]{6}',part[1]),'Invalid prop color')
            check(all(type(v) in (int,float) and math.isfinite(v) and abs(v)<10 for v in part[2:]),'Invalid geometry')
            check(min(part[5:8])>0,'Dimensions must be positive')
    avatar['prop'] = prop
    return b


def render(data, locale=None):
    book = validate(data)
    lang = book['lang']
    base = lang.split('-')[0].lower()
    if not locale:
        check(base in ('zh','en') and lang.lower() not in ('zh-tw','zh-hk','zh-hant','zh-mo'), 'Supply a translated --locale JSON for this language')
        locale = ASSETS / (base+'.json')
    keys = json.loads(read(ASSETS/'en.json')).keys()
    raw = json.loads(read(locale))
    ui = {k:raw[k] for k in keys}
    check(all(isinstance(x,str) and x.strip() for x in ui.values()),'Translate each UI label')
    check(ui['salutation'].count('{name}') == 1, 'Translate salutation with one {name} placeholder')
    png = lambda name: base64.b64encode((ASSETS/(name+'.png')).read_bytes()).decode()
    library = read(ASSETS/'three.min.js')
    license_text = read(ASSETS/'THREE-LICENSE.txt')
    model = '\n/*\n'+license_text+'\n*/\n'+read(ASSETS/'avatar.js')+'\n'+library+'\n'
    check('</script' not in model.lower(),'Unexpected closing tag')
    params = {
      'LANG':lang,'DIR':'rtl' if base in ('ar','fa','he','ur') else 'ltr',
      'YEAR':str(book['year']),'TITLE':html.escape(ui['title']),
      'MODEL':model,'BOOK':js(book),'UI':js(ui),
      'SCORE':base64.b64encode((ASSETS/'score.mp3').read_bytes()).decode('ascii') if data.get('music') is not False else '',
      'SCENES':js([[png('dawn'),png('brush')],[png('evening'),png('plane')]])
    }
    params.update({'LABEL_'+k:html.escape(v) for k,v in ui.items()})
    return re.sub(r'__([A-Za-z]+(?:_[A-Za-z]+)?)__', lambda m:params[m.group(1)], read(ASSETS/'layout.html'))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('book', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--locale',type=Path)
    args=parser.parse_args()
    try:
        check(args.output.suffix.lower()=='.html','Output must end in .html')
        document=render(json.loads(read(args.book)),args.locale)
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(document,encoding='utf-8')
    except (ValueError, TypeError, KeyError, OSError, ET.ParseError) as err:
        parser.error(str(err))
    print(args.output)


if __name__=='__main__':
    main()

