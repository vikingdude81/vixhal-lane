import re
from pypdf import PdfReader

r = PdfReader('chandrasekaran_2611.34924.pdf')
print('pages:', len(r.pages))
txt = '\n'.join((p.extract_text() or '') for p in r.pages)
open('chandra_text.txt', 'w', encoding='utf-8').write(txt)
for pat in [r'\(4\.7\)', r'\(4\.22\)', r'\(4\.26\)', r'\(4\.27\)',
            r'\(5\.19\)', r'\(C\.15b\)', r'\(C\.15e\)', r'\(D\.42',
            r'Weyl order', r'infinite product', r'fixed resolution']:
    ms = [m.start() for m in re.finditer(pat, txt)]
    print(pat, '->', len(ms), 'hits')
# print context around key anchors
def show(pat, w=380, maxhits=2):
    for i, m in enumerate(re.finditer(pat, txt)):
        if i >= maxhits: break
        s = max(0, m.start()-w); e = min(len(txt), m.end()+w)
        print('\n===', pat, f'hit {i+1}', '===')
        print(txt[s:e].replace('\n', ' '))
show(r'Weyl order')
show(r'infinite product')
show(r'fixed resolution')
