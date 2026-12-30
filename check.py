from html.parser import HTMLParser
from pathlib import Path
import ast
import json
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
assert len(reader.articles) == 57


plan = Path('CURRICULUM.md').read_text()
assert plan.count('\n## ') == 10
assert re.findall(r'^### \[(\d+) ·', plan, re.M) == [f'{i:02}' for i in range(1, 56)]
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
# Validate embedded snippets separately from runnable programs. Some snippets
# use values supplied by the surrounding discussion or an optional framework.
blocks = 0
for chapter in sorted(Path("chapters").glob("*.md")):
    md = chapter.read_text()
    assert md.count("```") % 2 == 0 and "## " in md, chapter
    for path in re.findall(r"labs/[\w.]+", md):
        assert Path(path).is_file(), (chapter, path)
    for lang, snippet in re.findall(r"```(\w+)\n(.*?)```", md, re.S):
        if lang == "python":
            ast.parse(snippet, filename=str(chapter))
        elif lang in {"json", "jsonl"}:
            for item in ([snippet] if lang == "json" else snippet.splitlines()):
                json.loads(item)
        elif lang in {"js", "javascript"}:
            subprocess.run(["node", "--input-type=module", "--check"],
                           input=snippet, text=True, check=True)
        else:
            continue
        blocks += 1

for example in Path('labs').glob('*.mjs'):
    subprocess.run(['node', '--check', str(example)], check=True)
# Only explicit offline commands belong here. request.mjs and retrieve.mjs
# connect to services and must never run as an implicit build step.
offline = """
agent attention checkout compact context coordination evaluate factory hybrid investigation
mcp_fixture memory release reminders research reviewer schedule service tokenizer
""".split()
commands = [[sys.executable, "-B", f"labs/{name}.py"] for name in offline]
commands += [["node", f"labs/{name}.mjs"] for name in ("retry", "investigate", "stream")]
for command in commands:
    result = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True, timeout=15)
    if command[-1] == "labs/factory.py":
        assert "Return to coder: Separate purchases remain distinct" in result.stdout
        assert result.stdout.endswith("Accepted for human review\n")
    print("Passed", command[-1])
print(f"55 chapters, {len(figures)} diagrams, {blocks} snippet checks and {len(commands)} offline labs passed")
