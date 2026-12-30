from pathlib import Path
from html.parser import HTMLParser
import subprocess,sys,xml.etree.ElementTree as ET
class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[];self.links=[];self.images=0
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if t=='a' and a['href'].startswith('#'):self.links.append(a['href'][1:])
        if t=='img':
            self.images+=1
            assert a['alt'] and a['src'].startswith('data:image/svg+xml;base64,')
subprocess.run([sys.executable,'build.py'],check=True)
text=Path('index.html').read_text()
p=Reader();p.feed(text)
assert len(p.ids)==len(set(p.ids)) and set(p.links)<=set(p.ids)
assert p.images==len(list(Path('figures').glob('*.svg')))
for f in Path('figures').glob('*.svg'): ET.parse(f)
for f in Path('labs').glob('*.mjs'): subprocess.run(['node','--check',str(f)],check=True)
subprocess.run(['node','--check'],input=text.split('<script>')[1].split('</script>')[0],text=True,check=True)
for f in ['labs/retry.mjs','labs/investigate.mjs']:subprocess.run(['node',f],check=True)
subprocess.run([sys.executable,'labs/memory.py'],check=True)
print('Reader anchors, diagrams, JS syntax and offline examples passed')
