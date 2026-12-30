from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys
import xml.etree.ElementTree as ET


class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
        self.images = 0
        self.articles = []
        self.navigation = []
        self.in_nav = False

    def handle_endtag(self, tag):
        if tag == 'nav':
            self.in_nav = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'nav':
            self.in_nav = True
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'article':
            self.articles.append(a['id'])
        if tag == 'a':
            href = a['href']
            if self.in_nav and href.startswith('#') and 'class' not in a:
                self.navigation.append(href[1:])
            if href.startswith('#'):
                self.links.append(href)
        if tag == 'img':
            self.images += 1
            assert a['alt'] and a['src'].startswith('data:image/svg+xml;base64,')


subprocess.run([sys.executable, 'build.py'], check=True)
text = Path('index.html').read_text()
reader = Reader()
reader.feed(text)
assert len(reader.ids) == len(set(reader.ids))
assert reader.navigation == reader.articles
assert {link[1:] for link in reader.links} <= set(reader.ids)
assert set(reader.articles) == {'c' + p.stem for p in Path('chapters').glob('*.md')} | {'source'}
assert text.count('Topic outline ·') == 10
assert text.count('<strong>Concepts</strong>') == 55

plan = Path('CURRICULUM.md').read_text()
assert plan.count('\n## ') == 10
assert re.findall(r'^### (\d+) ·', plan, re.M) == [f'{i:02}' for i in range(1, 56)]
for chapter in plan.split('\n### ')[1:]:
    fields = re.findall(r'^- \*\*([^*]+)\*\*', chapter, re.M)
    assert fields[:3] == ['Concepts', 'Diagram', 'Implementation'], chapter[:60]
    assert len(fields) == 4 and fields[3].startswith('Experiment ('), chapter[:60]
for source in ('README.md', 'CURRICULUM.md'):
    for link in re.findall(r'\]\(([^)]+)\)', Path(source).read_text()):
        if not link.startswith('https://'):
            assert Path(link.partition('#')[0]).is_file(), link

figures = list(Path('figures').glob('*.svg'))
assert reader.images == len(figures)
for figure in figures:
    ET.parse(figure)
for example in Path('labs').glob('*.mjs'):
    subprocess.run(['node', '--check', str(example)], check=True)
for example in ['labs/retry.mjs', 'labs/investigate.mjs']:
    subprocess.run(['node', example], check=True)
for example in ['labs/memory.py', 'labs/investigation.py']:
    subprocess.run([sys.executable, example], check=True)
result = subprocess.run([sys.executable, 'labs/factory.py'], check=True,
                        capture_output=True, text=True)
print(result.stdout)
assert "Return to coder: Separate purchases remain distinct" in result.stdout
assert result.stdout.endswith("Accepted for human review\n")
print('Reader, 55 topics, diagrams, JS syntax and offline examples passed')
