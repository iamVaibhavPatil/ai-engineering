"""Build a self-contained reader from this book's small Markdown subset."""
from pathlib import Path
from html import escape as e
import re, base64
root=Path(__file__).resolve().parent
def inline(t):
    t=re.sub(r'\x60([^\x60]+)\x60',r'<code>\1</code>',e(t))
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

def outline(topics):
    blocks = ['<details><summary>Topic outline · includes planned lessons</summary>']
    for topic in topics:
        title, rows = topic.strip().split('\n\n')
        blocks.append(f'<h3>{e(title.split(" · ", 1)[1])}</h3>')
        for row in rows.splitlines():
            field, value = re.fullmatch(r'- \*\*(.+?)\*\* — (.+)', row).groups()
            blocks.append(f'<p><strong>{e(field)}</strong> — {e(value)}</p>')
    return ''.join(blocks) + '</details>'


nav, articles, readings = [], [], []


def add_reading(key, part, title, body):
    nav.append(f'<li><a href="#{key}">{e(title)}</a></li>')
    articles.append(f'<article id="{key}"><small>{e(part)}</small><h2>{e(title)}</h2>'
                    f'{body}<footer><a href="#top">Back to top</a></footer></article>')


def chapter(path, part, extra=''):
    heading, body = (root/path).read_text().split('\n', 1)
    title = heading.removeprefix('# ')
    readings.append(f'- [{title}]({path})')
    add_reading('c' + Path(path).stem, part, title, render(body) + extra)


for part in (root/'CURRICULUM.md').read_text().split('\n## ')[1:]:
    opening, *topics = part.split('\n### ')
    label, intro = opening.split('\n\n', 1)
    readings.append(f'\n**{label}**\n')
    paths = re.findall(r'\((chapters/[\w-]+\.md)\)', intro)
    if not paths:
        raise ValueError(f'No reading linked in {label}')
    for path in paths:
        chapter(path, label, outline(topics) if path == paths[-1] else '')

readings.append('\n**Appendix**\n')
chapter('chapters/15.md', 'Appendix')
examples = []
for path in sorted((root/'labs').iterdir()):
    if path.suffix in {'.mjs', '.py'}:
        examples.append(f'<details><summary>labs/{e(path.name)}</summary>'
                        f'<pre><code>{e(path.read_text())}</code></pre></details>')
add_reading('source', 'Appendix', 'Lab source code', ''.join(examples))

template = (root/'templates/reader.in').read_text()
(root/'index.html').write_text(template.replace('CONTENTS', ''.join(nav))
                              .replace('ARTICLES', '\n'.join(articles)))
(root/'README.md').write_text((root/'guide.md.in').read_text()
                              .replace('CONTENTS', '\n'.join(readings).strip()))
