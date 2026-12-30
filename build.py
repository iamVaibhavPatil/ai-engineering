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
            out.append('<pre><small>'+e(lang)+'</small><code>'+e(src.strip())+'</code></pre>')
            continue
        for para in b.strip().split('\n\n'):
            if not para:continue
            if para.startswith('## '):out.append('<h2>'+inline(para[3:])+'</h2>')
            elif para.startswith('> '):out.append('<blockquote>'+inline(para[2:])+'</blockquote>')
            elif para.startswith('!['):
                alt,src=para[2:-1].split('](')
                enc=base64.b64encode((root/'chapters'/src).read_bytes()).decode()
                out.append(f'<figure><a href="data:image/svg+xml;base64,{enc}" download="{Path(src).name}"><img alt="{e(alt)}" src="data:image/svg+xml;base64,{enc}"></a></figure>')
            else:out.append('<p>'+inline(para)+'</p>')
    return ''.join(out)
nav=[];articles=[];titles=[]
for p in sorted((root/'chapters').glob('*.md')):
    n=p.stem
    title,body=p.read_text().split('\n',1)
    title=title[2:]
    titles.append(f'- [{n} · {title}](chapters/{n}.md)')
    group={'01':'I / Foundations','04':'II / Application state','08':'III / Agents','12':'IV / Production','15':'Appendix'}.get(n,'')
    if group:nav.append('<small>'+group+'</small>')
    nav.append(f'<a href="#c{n}"><b>{n}</b>{e(title)}</a>')
    articles.append(f'<article id="c{n}"><small>{"Chapter" if n!="15" else "Appendix"} / {n}</small><h1>{e(title)}</h1>'+render(body)+'</article>')
nav.append('<a href="#source"><b>+</b>Lab source code</a>')
articles.append('<article id="source"><small>Appendix / Code</small><h1>Lab source code</h1><p>Save each example in a labs folder with the filename shown. The repository includes them ready to run.</p>')
for f in sorted((root/'labs').iterdir()):
    if f.suffix in ['.mjs','.py']:articles.append('<details><summary>'+e(f.name)+'</summary><pre><code>'+e(f.read_text())+'</code></pre></details>')
articles.append('</article>')
template=(root/'reader.html.in').read_text()
(root/'index.html').write_text(template.replace('NAVIGATION',''.join(nav)).replace('ARTICLES',''.join(articles)))
(root/'README.md').write_text((root/'guide.md.in').read_text().replace('CONTENTS','\n'.join(titles)))
