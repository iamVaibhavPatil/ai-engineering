"""Build a self-contained reader from this book's small Markdown subset."""
from pathlib import Path
from html import escape as e
import re, base64
root=Path(__file__).resolve().parent
def code_link(match):
    value = match.group(1)
    lab = re.search(r"labs/([a-z_]+\.(?:py|mjs))", value)
    if lab:
        return f'<a href="#lab-{lab[1]}"><code>{value}</code></a>'
    return f"<code>{value}</code>"


def inline(t):
    t=re.sub(r'\x60([^\x60]+)\x60',code_link,e(t))
    return re.sub(r'\[([^\]]+)\]\((https://[^)]+)\)',r'<a href="\2" target="_blank" rel="noopener">\1 ↗</a>',t)
def render(body):
    out=[]
    for i,b in enumerate(body.split(chr(96)*3)):
        if i%2:
            lang,src=b.split('\n',1)
            out.append('<pre><code>'+e(src.strip())+'</code></pre>')
            continue
        for para in b.strip().split('\n\n'):
            if not para:continue
            if para.startswith('## '):out.append('<h3>'+inline(para[3:])+'</h3>')
            elif para.startswith('> '):out.append('<blockquote>'+inline(para[2:])+'</blockquote>')
            elif para.startswith('!['):
                alt,src=para[2:-1].split('](')
                enc=base64.b64encode((root/'chapters'/src).read_bytes()).decode()
                out.append(f'<figure><a href="data:image/svg+xml;base64,{enc}" download="{Path(src).name}"><img alt="{e(alt)}" src="data:image/svg+xml;base64,{enc}"></a></figure>')
            else:out.append('<p>'+inline(para)+'</p>')
    return ''.join(out)

nav, articles, readings = [], [], []


def add_reading(key, part, title, body):
    nav.append(f'<li><a href="#{key}">{e(title)}</a></li>')
    articles.append(f'<article id="{key}"><small>{e(part)}</small><h2>{e(title)}</h2>'
                    f'{body}<footer><a href="#top">Back to top</a></footer></article>')


def chapter(path, part, number=''):
    heading, body = (root/path).read_text().split('\n', 1)
    title = number + heading.removeprefix('# ')
    readings.append(f'- [{title}]({path})')
    add_reading('c' + Path(path).stem, part, title, render(body))


for part in (root/'CURRICULUM.md').read_text().split('\n## ')[1:]:
    opening, *topics = part.split('\n### ')
    label = opening.strip()
    nav.append(f'<li class="part">{e(label)}</li>')
    readings.append(f'\n**{label}**\n')
    for topic in topics:
        n, title, path = re.fullmatch(r'\[(\d+) · (.+)\]\((chapters/\d+\.md)\)', topic.splitlines()[0]).groups()
        assert path == f'chapters/{n}.md'
        assert (root/path).read_text().splitlines()[0] == '# ' + title
        chapter(path, label, n + ' · ')
nav.append('<li class="part">Appendix</li>')
readings.append('\n**Appendix**\n')
chapter('chapters/appendix.md', 'Appendix')
examples = []
for path in sorted((root/'labs').iterdir()):
    if path.suffix in {'.mjs', '.py'}:
        examples.append(f'<details><summary>labs/{e(path.name)}</summary>'
                        f'<pre id="lab-{e(path.name)}"><code>{e(path.read_text())}</code></pre></details>')
add_reading('source', 'Appendix', 'Lab source code', ''.join(examples))

template = (root/'templates/reader.in').read_text()
(root/'index.html').write_text(template.replace('CONTENTS', ''.join(nav))
                              .replace('ARTICLES', '\n'.join(articles)))
(root/'README.md').write_text((root/'guide.md.in').read_text()
                              .replace('CONTENTS', '\n'.join(readings).strip()))
