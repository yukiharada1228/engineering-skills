#!/usr/bin/env python3
"""Check distributable skills and their source provenance without local media."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]

def check_documents(video_ids):
    """Non-video sources (articles, slides, repositories, user notes) that were actually read."""
    path = ROOT / 'sources/documents.json'
    if not path.exists():
        return []
    documents = json.loads(path.read_text())
    seen = set()
    for doc in documents:
        ident = doc['id']
        assert re.fullmatch(r'[a-z0-9][a-z0-9-]+', ident) and ident not in seen and ident not in video_ids, ident
        seen.add(ident)
        assert doc['kind'] in {'article', 'slides', 'repository', 'book', 'user-notes'}, ident
        assert doc.get('url') or doc['kind'] == 'user-notes', ('Document needs url', ident)
        review = doc['review']
        assert review['status'] in {'read', 'unreadable'}, ident
        assert re.fullmatch(r'\d{4}-\d{2}-\d{2}', review['reviewed_on']), ident
        assert review.get('scope'), ('Document review needs scope', ident)
        if review['status'] == 'read':
            assert (ROOT / 'sources/notes' / f'{ident}.md').is_file(), ('Read document without notes', ident)
    # Only documents whose content was read may justify a skill reference.
    return [d for d in documents if d['review']['status'] == 'read']

def main():
    videos = json.loads((ROOT / 'sources/videos.json').read_text())
    ids = {v['id'] for v in videos}
    documents = check_documents(ids)
    assert len(ids) == len(videos), 'Duplicate source ID'
    playlists_path = ROOT / 'sources/playlists.json'
    if playlists_path.exists():
        playlists = json.loads(playlists_path.read_text())
        assert len({p['id'] for p in playlists}) == len(playlists), 'Duplicate playlist ID'
        by_id = {v['id']: v for v in videos}
        for playlist in playlists:
            assert playlist['url'] == f"https://www.youtube.com/playlist?list={playlist['id']}", playlist['id']
            for entry in playlist['entries']:
                ident = entry['id']
                assert re.fullmatch(r'[A-Za-z0-9_-]{11}', ident), ident
                assert ident in by_id, ('Unregistered playlist entry', ident)
                assert playlist['id'] in by_id[ident].get('playlist_ids', []), ('Missing membership', ident)
        for video in videos:
            if video.get('review', {}).get('caption_analysis') == 'reviewed':
                note = ROOT / 'sources/notes' / f"{video['id']}.md"
                assert note.is_file(), ('Reviewed without notes', video['id'])
    count = 0
    for path in sorted((ROOT / 'skills').glob('*/SKILL.md')):
        content = path.read_text()
        assert content.startswith('---\n'), path
        front = content.split('---', 2)[1]
        assert f'name: {path.parent.name}' in front, path
        assert re.search(r'^description: .+', front, re.M), path
        assert 'DRAFT' in content, path
        for target in re.findall(r'\]\(([^)]+)\)', content):
            if '://' not in target:
                assert (path.parent / target.split('#')[0]).is_file(), (path, target)
        refs = list((path.parent / 'references').glob('*.md'))
        assert refs, path
        for ref in refs:
            text = ref.read_text()
            matches = re.findall(r'youtube\.com/watch\?v=([\w-]{11})&t=(\d+)s', text)
            cited = [d for d in documents if d['url'] and d['url'] in text or f"source-id: {d['id']}" in text]
            assert matches or cited, ('Reference cites no registered source', ref)
            for ident, second in matches:
                assert ident in ids, (ref, ident)
                duration = next(v['duration'] for v in videos if v['id'] == ident)
                assert 0 <= int(second) < duration, (ref, second)
        count += 1
    assert count, 'No skills'
    forbidden = {'.mp4', '.webm', '.json3', '.vtt', '.srt'}
    for path in ROOT.rglob('*'):
        if any(part in {'local', '.git', '.venv'} for part in path.relative_to(ROOT).parts):
            continue
        assert path.suffix not in forbidden, path
    print(f'OK: {count} skills, {len(videos)} videos, {len(documents)} documents; references resolve; no raw media in distribution')

if __name__ == '__main__':
    main()
