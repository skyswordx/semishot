"""编译入门手册：python3 build.py <tex目录> [章文件名...] [--tiku]
把 \\ix{词} 改写成 \\index{拼音@词}，然后循环 xelatex → makeindex，页码和引用不再变化就停。
给了章文件名（如 ch08-photometry）是快速模式：只排这几章、只跑一轮，页码和引用沿用上次整本的结果，
输出 build/fast.pdf，不动 main.pdf。交付前要编整本。
加 --tiku 时整本编完手册以后，再编一本独立的习题册 build/tiku.pdf：封面、题目一览、各章的 本章习题精解、
书末的公式框索引（见 tiku-book.tex）。"""
import hashlib, os, re, shutil, subprocess, sys
from pypinyin import lazy_pinyin

src = sys.argv[1]
tiku = '--tiku' in sys.argv[2:]
only = [a for a in sys.argv[2:] if a != '--tiku']
if tiku and only:
    sys.exit('--tiku 要整本编译，不能和章文件名一起用')
out = os.path.join(src, 'build')
os.makedirs(out, exist_ok=True)
# TeX Live 可执行文件所在目录；留空就用 PATH 里的 xelatex、makeindex
TEX = os.environ.get('TEXBIN', '')
MAX_PASS = 6


def key(word):
    plain = re.sub(r'[$\\{}^]', '', word)
    return ''.join(lazy_pinyin(plain)).lower()


def conv(m):
    parts = []
    for p in m.group(1).split('!'):
        parts.append(p if '@' in p else f'{key(p)}@{p}')
    return r'\index{' + '!'.join(parts) + '}'


for f in os.listdir(src):
    if f.endswith('.tex'):
        s = open(os.path.join(src, f), encoding='utf-8').read()
        if f != 'main.tex':
            s = re.sub(r'\\ix\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}', conv, s)
        open(os.path.join(out, f), 'w', encoding='utf-8').write(s)


def run(cmd):
    r = subprocess.run(cmd, cwd=out, capture_output=True)
    return r.returncode


def snapshot():
    """下一轮要读进来的文件（aux、目录、各种一览、索引）的指纹；一轮前后相同就说明已经稳定。"""
    h = {}
    for f in os.listdir(out):
        if f.startswith('fast.') or f.rsplit('.', 1)[-1] in ('tex', 'pdf', 'log', 'ilg', 'idx', 'xdv'):
            continue
        h[f] = hashlib.md5(open(os.path.join(out, f), 'rb').read()).hexdigest()
    return h


def xe(name):
    return [os.path.join(TEX, 'xelatex') if TEX else 'xelatex', '-interaction=nonstopmode', '-file-line-error', name + '.tex']


def full(job, index=True):
    """循环编译 job.tex，直到下一轮要读的文件不再变化。"""
    for i in range(MAX_PASS):
        before = snapshot()
        rc = run(xe(job))
        print(('习题册 ' if job == 'tikubook' else '') + 'xelatex', i, rc)
        if rc:
            break
        if index:
            run([os.path.join(TEX, 'makeindex') if TEX else 'makeindex', job + '.idx'])
        if snapshot() == before:
            break
    else:
        print('跑满', MAX_PASS, '轮仍未稳定')


def report(job):
    tag = '习题册 ' if job == 'tikubook' else ''
    log = open(os.path.join(out, job + '.log'), encoding='utf-8', errors='replace').read()
    for l in log.splitlines():
        if re.match(r'^(\./)?[\w.-]+\.tex:\d+:', l) or l.startswith('!') or 'Missing character' in l or 'Package hbtk Warning' in l or ('undefined' in l.lower() and 'Reference' not in l):
            print(tag + l[:200])
    print(tag + 'undefined refs', len(re.findall(r"Reference `[^']*' on page \d+ undefined", log)))
    print(tag + 'overfull hbox', len(re.findall(r'^Overfull \\hbox', log, re.M)))
    m = re.search(r'Output written on %s.pdf \((\d+) pages' % job, log)
    print(tag + 'pages', m.group(1) if m else None)


def braced(s, i):
    """s[i] 是 {，返回配对的花括号里的内容。"""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '{':
            depth += 1
        elif s[j] == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j]
    return s[i + 1:]


def nocomment(s):
    return re.sub(r'(?<!\\)%.*', '%', s)


FML = re.compile(r'^\\@writefile\{fml\}\{\\contentsline \{[^}]*\}\{(.*)\}\{(\d+)\}\{[^}]*\}\\protected@file@percent \}$')


def tiku_sources():
    """按 main.tex 正文的 \\include 顺序数出各章的章号，取出每章的 本章习题精解 一节（到下一个节或章为止）
    和这一章公式框在手册里的编号、标题、页码，写成 tk-chapters.tex、tk-fml.tex 给 tiku-book.tex 用。"""
    body = nocomment(open(os.path.join(out, 'main.tex'), encoding='utf-8').read())
    body = body.split(r'\begin{document}', 1)[1]
    mainm = body.split(r'\mainmatter', 1)[1].split(r'\backmatter', 1)[0]
    ch, chapters, fml, n = 0, [], [], 0
    for t in re.finditer(r'\\setcounter\{chapter\}\{(-?\d+)\}|\\include\{([^}]+)\}', mainm):
        if t.group(1) is not None:
            ch = int(t.group(1))
            continue
        name = t.group(2)
        s = nocomment(open(os.path.join(out, name + '.tex'), encoding='utf-8').read())
        # 习题精解按约定写在 tiku-<章文件名>.tex，由章文件 \input；先把它展开再找 本章习题精解 一节
        def inc(m):
            f = os.path.join(out, m.group(1) if m.group(1).endswith('.tex') else m.group(1) + '.tex')
            return nocomment(open(f, encoding='utf-8').read()) if os.path.exists(f) else m.group(0)
        s = re.sub(r'\\input\s*\{(tiku-[^}]+)\}', inc, s)
        mc = re.search(r'\\chapter(\*?)\s*(?:\[[^\]]*\])?\s*\{', s)
        if not mc or mc.group(1):
            continue
        ch += 1
        title = braced(s, mc.end() - 1)
        head = '第零章' if ch == 0 else f'第 {ch} 章'
        aux = os.path.join(out, name + '.aux')
        items = []
        if os.path.exists(aux):
            for l in open(aux, encoding='utf-8', errors='replace'):
                m = FML.match(l.rstrip('\n'))
                if m:
                    t2 = re.sub(r'\s*\\mbox\s*\{\\sffamily\s*\\small\s*\[[^\]]*\]\}', '', m.group(1))
                    mf = re.match(r'【公式 (F\d+)】(.*)', t2)
                    if mf:
                        items.append(r'\hbtkfml{%s}{%s}{%s}' % (mf.group(1), mf.group(2).strip(), m.group(2)))
        if items:
            fml.append(r'\hbtkfmlch{%s\quad %s}' % (head, title))
            fml += items
        sec = re.search(r'\\section\s*\{本章习题精解\}', s)
        if not sec:
            continue
        rest = s[sec.end():]
        end = re.search(r'\\(?:section|chapter)\*?\s*[\[{]', rest)
        if end:
            rest = rest[:end.start()]
        n += 1
        open(os.path.join(out, 'tk-' + name + '.tex'), 'w', encoding='utf-8').write(
            '%% 由 build.py 从 %s.tex 的 本章习题精解 一节取出，不要手改\n\\setcounter{chapter}{%d}\n\\chapter{%s}%s\n'
            % (name, ch - 1, title, rest))
        chapters.append(r'\input{tk-%s}' % name)
    if not chapters:
        chapters = [r'\chapter*{习题精解}\noindent 各章还没有 本章习题精解 一节。']
    open(os.path.join(out, 'tk-chapters.tex'), 'w', encoding='utf-8').write('\n'.join(chapters) + '\n')
    open(os.path.join(out, 'tk-fml.tex'), 'w', encoding='utf-8').write('\n'.join(fml or ['手册里没有公式框。']) + '\n')
    pre = open(os.path.join(out, 'main.tex'), encoding='utf-8').read().split(r'\begin{document}', 1)[0]
    open(os.path.join(out, 'tikubook.tex'), 'w', encoding='utf-8').write(
        pre + open(os.path.join(out, 'tiku-book.tex'), encoding='utf-8').read())
    print('习题册：', n, '章有习题精解，', sum(1 for x in fml if x.startswith(r'\hbtkfml{')), '个公式框')


if only:
    job = 'fast'
    if os.path.exists(os.path.join(out, 'main.aux')):
        shutil.copy(os.path.join(out, 'main.aux'), os.path.join(out, 'fast.aux'))
    else:
        print('还没有整本编译的结果：页码引用会显示成 ??，只用来查错')
    s = open(os.path.join(out, 'main.tex'), encoding='utf-8').read()
    s = s.replace(r'\begin{document}', r'\includeonly{' + ','.join(only) + '}\n' + r'\begin{document}', 1)
    s = s.replace(r'\printindex', '')
    open(os.path.join(out, 'fast.tex'), 'w', encoding='utf-8').write(s)
    print('xelatex fast', run(xe(job)))
    report(job)
else:
    full('main')
    report('main')
    if tiku:
        tiku_sources()
        full('tikubook', index=False)
        report('tikubook')
        if os.path.exists(os.path.join(out, 'tikubook.pdf')):
            shutil.copy(os.path.join(out, 'tikubook.pdf'), os.path.join(out, 'tiku.pdf'))
            print('输出 build/tiku.pdf')
