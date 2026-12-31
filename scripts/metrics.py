"""Summarize a verified single-person conversations.json export locally, without printing message text."""
import argparse
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def read_zone(text):
    if re.fullmatch(r'[+-](?:[01]\d|2[0-3]):[0-5]\d', text):
        return timezone(timedelta(hours=int(text[1:3]), minutes=int(text[4:])) * (1 if text[0]=='+' else -1))
    return ZoneInfo(text)


def summarize(files, year, tz):
    dates, threads, seen = set(), set(), {}
    messages = set()
    missing_id = False
    missing_thread = False
    latest = None
    for path in files:
        records = json.loads(path.read_text(encoding='utf-8-sig'))
        if not isinstance(records, list):
            raise ValueError('Expected an array of exported conversations')
        for record in records:
            thread = record.get('conversation_id') or record.get('id')
            mapping = record.get('mapping')
            if not isinstance(mapping, dict):
                raise ValueError('Missing message mapping')
            for node in mapping.values():
                if 'message' not in node:
                    raise ValueError('Unexpected node format')
                message = node['message']
                if message is None:
                    continue
                if message['author']['role'] != 'user':
                    continue
                if (message.get('metadata') or {}).get('is_visually_hidden_from_conversation'):
                    continue
                stamp = message.get('create_time')
                if type(stamp) not in (float, int) or stamp <= 0:
                    raise ValueError('A user message lacks a valid Unix timestamp')
                when = datetime.fromtimestamp(stamp, tz)
                key = message.get('id') or node.get('id')
                if key:
                    if key in seen and seen[key] != (stamp, thread):
                        raise ValueError('Conflicting message IDs. Review duplicate exports and shared branches.')
                    seen[key] = (stamp, thread)
                if when.year != year:
                    continue
                dates.add(when.date())
                if key:
                    messages.add(key)
                else:
                    missing_id = True
                if thread:
                    threads.add(thread)
                else:
                    missing_thread = True
                if when.hour >= 22 or when.hour < 5:
                    score = (when.hour + 2) % 24, when.minute, when.second
                    if latest is None or score > latest[0]:
                        latest = score, when.isoformat(timespec='minutes')
    if not dates:
        raise ValueError('No matching user messages. Check scope and export schema before reporting a zero.')
    streak = best = 0
    for date in sorted(dates):
        streak = streak + 1 if date - timedelta(days=1) in dates else 1
        best = max(best, streak)
    return {'year': year, 'timezone': str(tz), 'counts': [len(dates), None if missing_thread else len(threads), None],
            'firstActiveDate': min(dates).isoformat(), 'lastActiveDate': max(dates).isoformat(),
            'userMessages': None if missing_id else len(messages),
            'monthlyActiveDays': {month: sum(d.month == month for d in dates)
                                  for month in sorted({d.month for d in dates})},
            'longestStreak': best, 'activeMonths': len({date.month for date in dates}),
            'latestNightLocal': latest[1] if latest else None}


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('files', type=Path, nargs='+')
    cli.add_argument('--year', required=True, type=int)
    cli.add_argument('--timezone', required=True, help='IANA zone or confirmed fixed offset, e.g. +08:00')
    args = cli.parse_args()
    try:
        print(json.dumps(summarize(args.files, args.year, read_zone(args.timezone)), ensure_ascii=False))
    except (ValueError, TypeError, KeyError, AttributeError, OSError, OverflowError, ZoneInfoNotFoundError) as exc:
        cli.error(str(exc))

