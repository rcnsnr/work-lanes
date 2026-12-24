#!/usr/bin/env python3
"""Offline checks of the distributed template and fictional first path."""
from pathlib import Path
from html.parser import HTMLParser
import re
import sys

root = Path(__file__).resolve().parents[1]
errors = []
files = [p for p in root.rglob('*') if p.is_file() and '.git' not in p.parts]
md_files = [p for p in files if p.suffix == '.md']
for path in md_files:
    text = path.read_text(encoding='utf-8')
    if not text.endswith('\n') or '\t' in text or re.search(r' +$', text, re.M):
        errors.append(f'{path.relative_to(root)}: Markdown whitespace')
    if text.count('```') % 2:
        errors.append(f'{path.relative_to(root)}: unclosed code fence')
    for target in re.findall(r'(?<!!)\[[^\]]+\]\(([^)]+)\)', text):
        target = target.split('#', 1)[0]
        if target and not re.match(r'\w+://', target) and not (path.parent / target).exists():
            errors.append(f'{path.relative_to(root)}: missing link {target}')
for path in files:
    if path.suffix not in ('.md', '') or path.name == 'verify.py':
        continue
    text = path.read_text(encoding='utf-8')
    patterns = [r'gh[pousr]_[A-Za-z0-9]{30,}', r'-----BEGIN [A-Z ]*PRIVATE KEY-----', r'/home/[A-Za-z0-9_-]+/', r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b']
    if any(re.search(p, text) for p in patterns):
        errors.append(f'{path.relative_to(root)}: possible sensitive data')
contract = (root / 'docs/contract.md').read_text()
for phrase in ('one writer', 'checker', 'read it back', 'cursor only after', 'Duplicate', 'older revision', 'parked', 'offline / unverified', 'sent', 'started', 'committed locally', 'pushed', 'tests passed', 'accepted by user'):
    if phrase.lower() not in contract.lower():
        errors.append(f'contract: missing {phrase}')
rehearsal = (root / 'examples/rehearsal.md').read_text().lower()
for phrase in ('offline / unverified', 'stale', 'duplicate', 'sent', 'started', 'local commit', 'pushed', 'tests passed', 'accepted', 'parked', 'readback', 'cursor'):
    if phrase not in rehearsal:
        errors.append(f'rehearsal: missing {phrase}')
setup = (root / 'docs/setup-prompt.md').read_text().lower()
blocks = re.findall(r'```text\n(.*?)```', setup, re.S)
if len(blocks) != 1:
    errors.append('bootstrap: expected exactly one copyable text block')
else:
    prompt = blocks[0]
    for phrase in ('responding in my language', 'private board', 'explicitly selected project', 'coordinator/executor', 'read-only', 'successful live access rehearsal', 'every 5 minutes', 'supported frequency', 'do not create duplicates', 'public repository', 'read it back', 'cursor', 'conflict', 'duplicate', 'stale', 'parked', 'do not request credentials', 'do not say it is running', 'disable the matching automation', 'next check', 'does not start a new codex task', 'separate checker'):
        if phrase not in prompt:
            errors.append(f'bootstrap: missing {phrase}')
    for phrase in ('do not create or enable a schedule', 'wait for my confirmation before placing'):
        if phrase in prompt:
            errors.append(f'bootstrap: obsolete restriction {phrase}')
monitoring = (root / 'docs/scheduled-monitoring.md').read_text().lower()
for phrase in ('not a second required prompt', 'live read-only rehearsal', 'read back', 'manually', 'last verified result'):
    if phrase not in monitoring:
        errors.append(f'advanced monitoring: missing {phrase}')
for guide in ('README.md', 'docs/hizli-baslangic.md', 'docs/apply-with-dot.md'):
    if 'setup-prompt.md' not in (root / guide).read_text():
        errors.append(f'{guide}: missing bootstrap link')
guide = (root / 'docs/apply-with-dot.md').read_text().lower()
for phrase in ('use this template', 'download zip', 'read-only', 'salt okunur', 'fictional', 'kurgusal', 'five minutes', 'beş dakika'):
    if phrase not in guide:
        errors.append(f'dot guide: missing {phrase}')
if 'docs/apply-with-dot.md' not in (root / 'README.md').read_text():
    errors.append('README.md: missing Dot guide link')
readme = (root / 'README.md').read_text()
for phrase in ('Who it is for', 'not a Codex UI', 'Fictional example', 'https://github.com/sponsors/rcnsnr'):
    if phrase not in readme:
        errors.append(f'README: missing {phrase}')
if (root / '.github/FUNDING.yml').read_text() != 'github: rcnsnr\n':
    errors.append('funding: unexpected sponsor configuration')
class PreviewParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.details = 0
        self.current_lane = None
        self.lane_links = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'a':
            self.links.append(attrs.get('href', ''))
            if self.current_lane:
                self.lane_links[self.current_lane].append(attrs.get('href', ''))
        if tag == 'details':
            self.details += 1
            self.current_lane = attrs.get('data-lane')
            if not self.current_lane or self.current_lane in self.lane_links:
                errors.append('interactive preview: missing or duplicate lane identity')
            else:
                self.lane_links[self.current_lane] = []
        if tag in ('script', 'iframe') or (tag == 'link' and attrs.get('href')):
            errors.append('interactive preview: unexpected external-capable resource')

    def handle_endtag(self, tag):
        if tag == 'details':
            self.current_lane = None

preview = PreviewParser()
preview.feed((root / 'examples/board-preview.html').read_text())
if preview.details != 6 or not preview.links:
    errors.append('interactive preview: expected six expandable lanes and links')
for lane, links in preview.lane_links.items():
    expected = {f'#{lane}-{kind}' for kind in ('coordinator', 'executor', 'evidence')}
    if not expected.issubset(links) or any(link not in expected for link in links):
        errors.append(f'interactive preview: inconsistent links for {lane}')
for link in preview.links:
    if not link.startswith('#') or link[1:] not in preview.ids:
        errors.append('interactive preview: invalid or nonlocal link')
if not (root / 'assets/work-lanes-preview.png').is_file():
    errors.append('README preview image missing')
handoff_contract = (root / 'docs/contract.md').read_text().lower()
bootstrap = (root / 'docs/setup-prompt.md').read_text().lower()
migration = (root / 'docs/scheduled-monitoring.md').read_text().lower()
for label, text in (('contract', handoff_contract), ('bootstrap', bootstrap), ('migration', migration)):
    for phrase in ('same project and role', 'pending / unverified', 'read back', 'schedule', 'cursor', 'conflict'):
        if phrase not in text:
            errors.append(f'handoff {label}: missing {phrase}')
for phrase in ('verified handoff', 'successor inaccessible', 'wrong project or role', 'delayed old-source event', 'duplicate event', 'readback failure'):
    if phrase not in rehearsal:
        errors.append(f'handoff rehearsal: missing {phrase}')
demo = (root / 'examples/demo.md').read_text().splitlines()
rows = [line for line in demo if line.startswith('| Sample guide |')]
if len(rows) != 1 or len(rows[0].split('|')) != 7:
    errors.append('demo: expected one lane with five fields')
if not any(line.startswith('Coordinator:') and 'Executor:' in line and '](' in line for line in demo):
    errors.append('demo: missing one-line detail and evidence link')
if errors:
    print('\n'.join(errors))
    sys.exit(1)
print(f'PASS: {len(md_files)} Markdown files; local links, hygiene, sensitive-data patterns, contract and fictional rehearsal')
