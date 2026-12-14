#!/usr/bin/env python3
"""Audit playlist-to-skill provenance; optionally verify ignored local research inputs."""
import argparse
import collections
import datetime
import hashlib
import json
import pathlib
import re
ROOT = pathlib.Path(__file__).resolve().parents[1]

def audit(root, local=False):
    videos = json.loads((root / 'sources/videos.json').read_text())
    playlists = json.loads((root / 'sources/playlists.json').read_text())
    selected = {v['id']: v for v in videos if v.get('playlist_ids')}
    entries = [e['id'] for p in playlists for e in p['entries']]
    errors = []
    if set(entries) != set(selected):
        errors.append('Playlist entries and registered membership differ')
    skills = collections.defaultdict(set)
    for path in sorted((root / 'skills').glob('*/SKILL.md')):
        for target in re.findall(r'\]\((references/[^)#]+)', path.read_text()):
            ref = path.parent / target
            if not ref.is_file():
                errors.append(f'Missing linked reference: {ref.relative_to(root)}')
                continue
            for ident in set(re.findall(r'youtube\.com/watch\?v=([\w-]{11})', ref.read_text())) & set(selected):
                skills[ident].add(path.parent.name)
                note = root / 'sources/notes' / f'{ident}.md'
                if ref.name == f'{ident}.md' and note.is_file() and note.read_bytes() != ref.read_bytes():
                    errors.append(f'{ident}: bundled reference differs from canonical notes')
    reviewed = 0
    local_lines = 0
    for ident, video in selected.items():
        review = video.get('review', {})
        if review.get('caption_analysis') != 'reviewed':
            continue
        reviewed += 1
        prefix = f'{ident}: '
        note = root / 'sources/notes' / f'{ident}.md'
        if not note.is_file() or not skills[ident]:
            errors.append(prefix + 'reviewed source has no notes or linked skill')
        digest = review.get('caption_transcript_sha256', '')
        if not re.fullmatch(r'[0-9a-f]{64}', digest):
            errors.append(prefix + 'missing or invalid transcript hash')
        span = review.get('caption_review_range_seconds', [])
        if len(span) != 2 or not 0 <= span[0] <= span[1] <= video['duration']:
            errors.append(prefix + 'invalid review range')
        if not review.get('reviewed_on'):
            errors.append(prefix + 'missing review date')
        if local:
            directory = root / 'local/raw' / ident
            raw = directory / 'transcript.txt'
            captions = sorted(directory.glob('*.ja-orig.json3')) or sorted(directory.glob('*.ja.json3'))
            for file in [raw, directory / f'{ident}.info.json', directory / f'{ident}.mp4']:
                if not file.is_file() or not file.stat().st_size:
                    errors.append(prefix + f'missing or empty input: {file.name}')
            if not raw.is_file() or not captions:
                errors.append(prefix + 'cannot verify transcript against downloaded captions')
                continue
            if hashlib.sha256(raw.read_bytes()).hexdigest() != digest:
                errors.append(prefix + 'transcript hash mismatch')
            lines = []
            for event in json.loads(captions[0].read_text()).get('events', []):
                value = ''.join(s.get('utf8', '') for s in event.get('segs', [])).strip().replace('\n', ' ')
                if value:
                    lines.append(f"[{event['tStartMs']//1000:05d}] {value}")
            local_lines += len(lines)
            if ('\n'.join(lines) + '\n').encode() != raw.read_bytes():
                errors.append(prefix + 'transcript differs from caption reconstruction')
            if lines and len(span) == 2 and int(re.match(r'\[(\d+)\]', lines[-1])[1]) > span[1]:
                errors.append(prefix + 'review range does not cover final caption')
            if lines and len(span) == 2 and int(re.match(r'\[(\d+)\]', lines[0])[1]) < span[0]:
                errors.append(prefix + 'review range does not cover first caption')
    return {'playlists': len(playlists), 'entries': len(entries), 'unique': len(selected),
            'reviewed': reviewed, 'covered': sum(bool(skills[i]) for i in selected),
            'skills': len(set().union(*skills.values())) if skills else 0,
            'local_lines': local_lines, 'errors': errors}, selected, skills, entries

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local', action='store_true', help='Verify ignored media presence and caption hashes')
    parser.add_argument('--require-complete', action='store_true', help='Fail when any registered video is pending')
    parser.add_argument('--write', action='store_true', help='Write docs/AICIA_COVERAGE.md after passing')
    args = parser.parse_args()
    report, selected, skills, entries = audit(ROOT, args.local)
    if args.require_complete and report['reviewed'] != report['unique']:
        report['errors'].append('Registered playlist videos still pending')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report['errors']:
        raise SystemExit(1)
    if args.write:
        date = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()
        lines = ['# 再生リスト動画とSkillの対応監査', '', f'監査日: {date} JST。登録済み再生リストのスナップショット。', '',
                 f"{report['playlists']}リスト・延べ{report['entries']}本・重複除外{report['unique']}本。字幕精読{report['reviewed']}本、Skill対応{report['covered']}本、対応するSkillは{report['skills']}個。", '',
                 'SKILL.mdから辿れる同梱referenceと出典メモ、確認日・範囲・字幕SHA-256を点検。字幕精読の記録を監査するもので、未実施の視聴やモデル性能を認定しない。全件DRAFT。', '']
        if args.local:
            lines += [f"ローカル入力の存在と非空、字幕ハッシュ、取得json3からの全文再構成を確認。計{report['local_lines']:,}行。全ての最終字幕が記録済み確認範囲内。元動画・字幕は配布しない。", '']
        lines += ['再実行: `python3 scripts/coverage_audit.py --require-complete`。原資料のある環境では `--local`、対応表の更新には `--write` を追加する。', '',
                  '| 動画 | 字幕確認範囲（秒） | 対応するSkill |', '|---|---:|---|']
        for ident in dict.fromkeys(entries):
            v = selected[ident]
            title = v['title'].replace('|', '／').replace('\n', ' ')
            span = v.get('review', {}).get('caption_review_range_seconds')
            span_text = f'{span[0]}〜{span[1]}' if span else '未確認'
            links = '、'.join(f'[{s}](../skills/{s}/SKILL.md)' for s in sorted(skills[ident])) or '未対応'
            lines.append(f"| [{title}](../sources/notes/{ident}.md) | {span_text} | {links} |")
        (ROOT / 'docs/AICIA_COVERAGE.md').write_text('\n'.join(lines) + '\n')

if __name__ == '__main__':
    main()
