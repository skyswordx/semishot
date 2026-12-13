"""由 docs/notes/*.md 生成术语表：python3 tools/glossary.py
输出 tex/gl-terms.tex，由 ch98-glossary.tex 用 \\input 读入。
2026-12-07 精简：符号表、信号词表不再生成（笔记里的符号、信号词两节保留作底稿）；
第零章笔记的 日常类比 一节接在对应术语的释义后面。
笔记里每节的条目一行一条，列之间用 | 分开（Markdown 表格或裸行都可以）。"""
import os, re, sys
sys.path.insert(0, os.environ.get('PYPINYIN_PATH', ''))
from pypinyin import lazy_pinyin

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, 'docs', 'notes')
ORDER = ['ch00b-primer', 'ch01-crystal', 'ch02-band', 'ch03-mass', 'ch04-impurity',
         'ch05-stat', 'ch05b-drift', 'ch06-noneq', 'ch07-examples', 'ch08-pn']


def fix(cell):
    """把数学环境外的 cm^-3 一类写法改成 $\\mathrm{cm^{-3}}$。"""
    cell = re.sub(r'(?<!\\)%', r'\\%', cell)
    parts = re.split(r'(\$[^$]*\$)', cell)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r'([A-Za-z]+)\^(-?\d+)', r'$\\mathrm{\1^{\2}}$', parts[i])
    return ''.join(parts)


def sections(text):
    cur, out = None, {}
    for line in text.splitlines():
        if line.startswith('#'):
            h = line.lstrip('#').strip()
            cur = ('类比' if '类比' in h else '入门' if '入门列' in h else '术语' if '术语' in h else '信号' if '信号' in h
                   else '符号' if '符号' in h else '标签' if '标签' in h else None)
            continue
        if cur and '|' in line and not re.match(r'^\s*\|?\s*-{3}', line):
            s = line.strip()
            if s.startswith('|'):
                s = s[1:]
            if s.endswith('|'):
                s = s[:-1]
            s = re.sub(r'\$[^$]*\$', lambda m: m.group(0).replace('|', '\x00'), s)
            cells = [fix(c.strip().replace('\x00', '|')) for c in s.split('|')]
            if cells[0] in ('术语', '概念', '信号词', '符号', '标签', '标签名', '题干里出现'):
                continue
            out.setdefault(cur, []).append(cells)
    return out


def key(t):
    plain = re.sub(r'\$[^$]*\$|[\\{}^_]', '', t).strip() or t
    return ''.join(lazy_pinyin(plain)).lower()


def ref(lbl):
    lbl = lbl.strip().strip('`')
    return r'\pageref{%s}' % lbl if lbl else ''


notes = {}
for ch in ORDER:
    p = os.path.join(NOTES, ch + '.md')
    if os.path.exists(p):
        notes[ch] = sections(open(p, encoding='utf-8').read())
    else:
        print('缺笔记', ch)

intro = {}
for cells in notes.get('ch00b-primer', {}).get('入门', []):
    if len(cells) >= 2:
        for t in re.split('[、，,]', cells[0]):
            intro[t.strip()] = cells[1].strip('` ')

# 第零章正文：按节切开，没在笔记里写入门页的术语，到第零章里找它第一次出现的那一节
primer_secs = []
_pt = open(os.path.join(ROOT, 'tex', 'ch00b-primer.tex'), encoding='utf-8').read()
_pt = re.sub(r'(?<!\\)%.*', '', _pt)
for part in re.split(r'(?=\\section\{)', _pt):
    m = re.search(r'\\label\{(sec:p-[\w-]+)\}', part)
    if m:
        primer_secs.append((m.group(1), part))


def find_intro(name):
    core = re.sub(r'\$[^$]*\$|（[^）]*）|\([^)]*\)', '', name).strip()
    cands = [c.strip() for c in re.split(r'[、，,]', core) if len(c.strip()) >= 2]
    # 取这个词出现次数最多的那一节（第一次出现的地方常常只是预告）
    best, cnt = '', 0
    for c in cands:
        for lbl, txt in primer_secs:
            k = txt.count(c)
            if k > cnt:
                best, cnt = lbl, k
        if best:
            return best
    return ''


terms = {}
for ch in ORDER:
    for cells in notes.get(ch, {}).get('术语', []):
        if len(cells) < 2:
            continue
        cells += [''] * (4 - len(cells))
        name, desc, intro_l, det = cells[0], cells[1], cells[2].strip('` '), cells[3].strip('` ')
        name = re.sub(r'\*\*', '', name)
        if name in terms:
            old = terms[name]
            if not old['det'] and det:
                old['det'] = det
            if not old['intro'] and intro_l:
                old['intro'] = intro_l
            continue
        terms[name] = dict(desc=desc, intro=intro_l or intro.get(name, ''), det=det)

analog = {}
for ch in ORDER:
    for cells in notes.get(ch, {}).get('类比', []):
        if len(cells) >= 2:
            analog[cells[0]] = cells[1]
for name, a in analog.items():
    if name not in terms:
        print('类比没有对应的术语', name)
    elif '〔' not in terms[name]['desc']:
        terms[name]['desc'] += '〔%s〕' % a

for t in terms:
    if not terms[t]['intro']:
        terms[t]['intro'] = find_intro(t)

rows, last = [], None
for name in sorted(terms, key=key):
    letter = key(name)[:1].upper()
    if letter != last:
        rows.append(r'\multicolumn{4}{@{}l}{\rule{0pt}{15pt}\normalsize\sffamily\bfseries %s}\\*' % letter)
        last = letter
    t = terms[name]
    rows.append('%s & %s & %s & %s\\\\' % (name, t['desc'], ref(t['intro']), ref(t['det'])))
open(os.path.join(ROOT, 'tex', 'gl-terms.tex'), 'w', encoding='utf-8').write(r"""\noindent 术语按第一个字的拼音排序。\textbf{入门}列是第零章的页码，第一次接触时先看这里；\textbf{详解}列是正文的页码，空白表示没有。〔〕里是日常类比。

{\footnotesize\setlength{\tabcolsep}{2.5pt}\renewcommand{\arraystretch}{1.16}
\begin{longtable}{@{}P{3.2cm}P{11.9cm}>{\raggedleft\arraybackslash}p{0.8cm}>{\raggedleft\arraybackslash}p{0.8cm}@{}}
\toprule
术语 & 释义 & 入门 & 详解\\ \midrule
\endfirsthead
\toprule
术语 & 释义 & 入门 & 详解\\ \midrule
\endhead
\bottomrule
\endfoot
%s
\end{longtable}}
""" % '\n'.join(rows))

print('术语', len(terms))
