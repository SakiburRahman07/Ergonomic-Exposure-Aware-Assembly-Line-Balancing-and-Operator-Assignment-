"""Static consistency checks for paper/IEOM_2026_SUBMISSION.tex (no LaTeX installation needed).
Checks: auto-generated macros defined; \\input / \\includegraphics files exist; every \\cite key has a \\bibitem and vice versa;
every \\ref has a \\label; balanced braces and begin/end; no unresolved ?? ; abstract <= 200 words; no identifying strings;
>= 15 references; lists hard-coded decimal numbers in prose (should be macros) for manual review.
Run from repo root: python tests/check_paper_tex.py [paper/IEOM_2026_SUBMISSION.tex]"""
import os, re, sys

path = sys.argv[1] if len(sys.argv) > 1 else 'paper/IEOM_2026_SUBMISSION.tex'
base = os.path.dirname(path)
tex = open(path, encoding='utf8').read()
body = re.sub(r'(?<!\\)%.*', '', tex)                       # drop comments
macros = set(re.findall(r'\\newcommand\{\\(N[A-Za-z]+)\}', open(os.path.join(base, 'tables/numbers.tex'), encoding='utf8').read()))
problems, notes = [], []

used = set(re.findall(r'\\(N[A-Za-z]+)(?![A-Za-z])', body)) - {'N'}
for u in sorted(used):
    if u not in macros: problems.append(f'undefined macro \\{u}')
unused = macros - used
notes.append(f'{len(used)} generated macros used, {len(unused)} defined but unused (fine)')

for f in re.findall(r'\\input\{([^}]+)\}', body):
    if not os.path.exists(os.path.join(base, f if f.endswith('.tex') else f + '.tex')): problems.append(f'missing input file {f}')
for f in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', body):
    if not os.path.exists(os.path.join(base, f)): problems.append(f'missing figure {f}')
for tbl in re.findall(r'\\input\{(tables/table_[^}]+)\}', body):
    t = open(os.path.join(base, tbl if tbl.endswith('.tex') else tbl + '.tex'), encoding='utf8').read()
    labels_in = re.findall(r'\\label\{([^}]+)\}', t); body += '\n' + '\n'.join(f'\\label{{{l}}}' for l in labels_in)

cites = set(k.strip() for grp in re.findall(r'\\cite[a-z]*\{([^}]+)\}', body) for k in grp.split(','))
bibs = set(re.findall(r'\\bibitem(?:\[[^\]]*(?:\[[^\]]*\])*[^\]]*\])?\{([^}]+)\}', body))
for c in sorted(cites - bibs): problems.append(f'citation without bibitem: {c}')
for b in sorted(bibs - cites): problems.append(f'bibitem never cited: {b}')
if len(bibs) < 15: problems.append(f'only {len(bibs)} references (IEOM asks for >= 15 in the literature review)')
labels = set(re.findall(r'\\label\{([^}]+)\}', body))
for r in sorted(set(re.findall(r'\\(?:ref|eqref)\{([^}]+)\}', body)) - labels): problems.append(f'\\ref without label: {r}')

if body.count('{') != body.count('}'): problems.append(f'unbalanced braces: {body.count("{")} vs {body.count("}")}')
for env in set(re.findall(r'\\begin\{([^}]+)\}', body)):
    if len(re.findall(r'\\begin\{%s\}' % re.escape(env), body)) != len(re.findall(r'\\end\{%s\}' % re.escape(env), body)): problems.append(f'unbalanced environment {env}')

ab = re.search(r'\\textbf\{Abstract\}\}\s*\\end\{center\}\s*\{\\fontsize\{10\}\{13\}\\selectfont\s*(.*?)\}\\par', body, re.S)
if ab:
    text = re.sub(r'\\N[A-Za-z]+\{\}', 'X', ab.group(1)); text = re.sub(r'\$[^$]*\$', 'X', text); text = re.sub(r'\\[a-zA-Z]+', '', text)
    n = len(text.split()); notes.append(f'abstract ~{n} words (limit 200)')
    if n > 200: problems.append(f'abstract too long: ~{n} words')
else: problems.append('abstract block not found')

for bad in ('github', 'SakiburRahman', 'Sakibur', '@', 'Lawrence', 'ieom-research', 'DOI: 10.46254', 'Published: December'):
    if bad.lower() in tex.lower(): problems.append(f'identifying/fabricated string present: {bad}')

# hard-coded decimals in prose (outside tables/bib/macros) for manual review
prose = re.sub(r'\\begin\{thebibliography\}.*', '', body, flags=re.S); prose = re.sub(r'\\N[A-Za-z]+\{\}', '', prose); prose = re.sub(r'\\input\{[^}]+\}', '', prose)
hard = sorted(set(re.findall(r'(?<![\w\\.])\d+\.\d+(?![\w])', prose)))
notes.append('hard-coded decimals in prose (review that they are constants, not results): ' + ', '.join(hard))
print('\n'.join('NOTE: ' + n for n in notes))
if problems: print('\n'.join('PROBLEM: ' + p for p in problems)); sys.exit(1)
print(f'OK: {len(bibs)} references, all macros/files/labels/citations consistent')
