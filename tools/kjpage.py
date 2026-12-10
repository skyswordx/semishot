"""查课件页码：python3 tools/kjpage.py <课件文字目录> <课件编号|all> <正则>
课件文字目录里是 pdftotext 导出的 txt（页与页之间用换页符分开），文件名以「第X章Y」开头，编号写成 X-Y。
输出每个命中页的编号、页码（PDF 页序；pptx 转成 PDF 后即幻灯片序号）和命中的那一行。"""
import os, re, sys

d, want, pat = sys.argv[1], sys.argv[2], re.compile(sys.argv[3])
for f in sorted(os.listdir(d)):
    m = re.match(r'第(\d)章(\d)', f)
    if not m or not f.endswith('.txt'):
        continue
    kid = f'{m.group(1)}-{m.group(2)}'
    if want != 'all' and want != kid:
        continue
    pages = open(os.path.join(d, f), encoding='utf-8', errors='replace').read().split('\f')
    for i, p in enumerate(pages, 1):
        for line in p.splitlines():
            if pat.search(line):
                print(f'{kid} p{i}: {" ".join(line.split())[:90]}')
