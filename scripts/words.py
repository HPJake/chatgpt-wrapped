"""Count reviewed, tokenized user messages locally. Output candidates for editorial review."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import unicodedata


def normalized(token):
    if not isinstance(token, str) or not token.strip():
        raise ValueError('Expected nonempty word tokens')
    return unicodedata.normalize('NFKC', token.strip()).casefold()


# Match whole normalized tokens only. Keep short meaningful terms like 画, 猫, AI and C++.
STOP_WORDS = frozenset("""
的 地 得 了 着 著 过 過 是 有 没 沒 没有 沒有 在 于 於 到 从 從 给 給 把 被 让 讓 对 對 为 為
我 你 您 他 她 它 我们 我們 你们 你們 他们 他們 她们 她們 它们 它們 自己 大家 别人 別人
这 這 那 这个 這個 那个 那個 这些 這些 那些 这里 這裡 那里 那裡 哪 哪个 哪個 什么 什麼 怎么 怎麼
怎样 怎樣 怎么样 怎麼樣 为什么 為什麼 谁 誰 多少 几 幾 那么 那麼 这么 這麼 这样 這樣 那样 那樣
和 与 與 或 或者 而 而且 以及 但 但是 不过 不過 可是 因为 因為 所以 如果 然后 然後 就是 其实 其實
还 還 还是 還是 也 又 再 都 很 更 最 太 就 只 才 已 已经 已經 一直 比 比较 比較 真 真的 确实 確實
不 别 別 无 無 并 並 并且 並且 也许 也許 可能 应该 應該 必须 必須 可以 可不可以 能 能不能 会 會
要 想 需要 想要 请 請 帮 幫 帮我 幫我 麻烦 麻煩 谢谢 謝謝 你好 您好 好的 好 行 可以吗 可以嗎
一 个 個 一个 一個 一些 一下 一点 一點 一点点 一起 次 种 種 吗 嗎 呢 啊 呀 吧 啦 嘛 哦 喔 嗯 哎 哈
唉 呃 诶 噢 呐 哪儿 来 來 去 做 看 看看 觉得 覺得 说 說 知道 如何 是否 是不是 还有 還有 的话 的話
a an the and or of to for in on at out by from with as if than then but so nor yet because about into through
i me my mine we us our ours you your yours he him his she her hers they them their theirs it its this that these those
am is are was were be been being have has had having do does did done will would can could shall should may might must
how why when where what who whom which whose there here any some all each every no not just very too also more most
please thanks thank hi hey hello ok okay well um uh yeah yes now again really like want need help give tell make
i'm i've i'll i'd you're we're it's that's there's don't doesn't didn't can't won't isn't aren't let's
""".split())


def is_content_word(token, extra=frozenset()):
    value = normalized(token).replace('’', "'")
    value = value.strip(' \t\r\n“”‘’「」『』《》"\'.,!?;:，。！？、；：()（）[]【】')
    if not any(c.isalpha() for c in value):
        return False
    if re.fullmatch(r'[哈呵嘿啊呀嗯哦噢呃嘻啦唉哎]+|(?:ha|he|lol)+|https?://.*|www\..*', value):
        return False
    return any(part not in STOP_WORDS and part not in extra for part in value.split())


def summarize(rows, extra=frozenset()):
    if not isinstance(rows, list) or not rows:
        raise ValueError('Supply a nonempty array of reviewed user messages')
    seen = {}
    counts, messages = Counter(), Counter()
    chat_sets = defaultdict(set)
    examples = {}
    for row in rows:
        key, chat = row['id'], row['chat']
        if not all(isinstance(k, str) and k.strip() for k in (key, chat)):
            raise ValueError('Each message needs a stable id and chat id')
        if key in seen:
            if seen[key] != row:
                raise ValueError('Conflicting rows for a message id')
            continue
        seen[key] = row
        if not isinstance(row['sentences'], list):
            raise ValueError('Expected an array of tokenized sentences')
        in_message = set()
        for sentence in row['sentences']:
            if not isinstance(sentence, list):
                raise ValueError('Each sentence must be an array of words')
            tokens = tuple(map(normalized, sentence))
            eligible = [is_content_word(token, extra) for token in tokens]
            for start in range(len(tokens)):
                for size in range(1, min(6, len(tokens) - start) + 1):
                    # Don't stitch phrases together across an omitted word.
                    if not any(eligible[start:start + size]):
                        continue
                    term = tokens[start:start + size]
                    counts[term] += 1
                    in_message.add(term)
                    chat_sets[term].add(chat)
                    examples.setdefault(term, sentence[start:start + size])
        messages.update(in_message)

    def describe(term):
        return dict(tokens=examples[term], occurrences=counts[term],
                    messages=messages[term], chats=len(chat_sets[term]))

    words = [k for k in counts if len(k) == 1]
    phrases = [k for k in counts if len(k) > 1 and len(chat_sets[k]) >= 2]
    words.sort(key=lambda k: (-counts[k], -len(chat_sets[k]), k))
    phrases.sort(key=lambda k: (-len(chat_sets[k]), -messages[k], -len(k), k))
    return dict(reviewedMessages=len(seen),
                tiedAtTop=sum(counts[k] == counts[words[0]] for k in words),
                words=[describe(k) for k in words[:20]],
                recurringCandidates=[describe(k) for k in phrases[:40]])


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input', type=Path)
    cli.add_argument('--stopwords', type=Path, help='Optional extra exclusions, one UTF-8 word per line')
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'))
        lines = args.stopwords.read_text(encoding='utf-8-sig').splitlines() if args.stopwords else []
        extra = {normalized(line).replace('’', "'") for line in lines if line.strip()}
        print(json.dumps(summarize(data, extra), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        cli.error(str(exc))
