"""Count reviewed, tokenized user messages locally. Output candidates for editorial review."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import unicodedata


def normalized(token):
    if not isinstance(token, str) or not token.strip():
        raise ValueError('Expected nonempty word tokens')
    return unicodedata.normalize('NFKC', token.strip()).casefold()


def summarize(rows):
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
            for start in range(len(tokens)):
                for size in range(1, min(6, len(tokens) - start) + 1):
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
    args = cli.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'))
        print(json.dumps(summarize(data), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        cli.error(str(exc))
