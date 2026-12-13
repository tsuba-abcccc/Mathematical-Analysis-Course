"""usage: python3 chk.py SEC   检查新写的 work/sec_SEC.tex: 排版约定、环境配对、label 不重名、只有一个的环境用 single、引用存在; 给出段落统计."""
import re,sys,os
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1]
n=open(f'{H}/work/sec_{S}.tex',encoding='utf-8').read(); pre=open(f'{H}/orig/head_to_3.3.tex',encoding='utf-8').read()
others=''.join(open(f'{H}/work/{f}',encoding='utf-8').read() for f in sorted(os.listdir(H+'/work')) if f.endswith('.tex') and f!=f'sec_{S}.tex')
bad=[]
if not n.startswith('\\section{'): bad.append('第一行应是 \\section{...}')
for x in ['\\chapter','\\end{document}','\\dfrac','\\sum','\\prod','，','。','（','）','：','；','！','\\eqref','\\begin{equation','\\begin{align}','?']:
    if x in n: bad.append(f'含有 {x} ({n.count(x)} 处)')
lb=re.findall(r'\\label\{([^}]*)\}',n); allpre=set(re.findall(r'\\label\{([^}]*)\}',pre+others))
for l in lb:
    if l in allpre or lb.count(l)>1: bad.append('label 重名: '+l)
    if not re.match(r'(ex|thm|def|prop|cor):c3-',l): bad.append('label 命名不合约定: '+l)
known=allpre|set(lb)
for r in set(re.findall(r'\\ref\{([^}]*)\}',n)):
    if r not in known: bad.append('引用不存在: '+r)
for e in set(re.findall(r'\\begin\{(\w+\*?)\}',n)):
    if n.count('\\begin{%s}'%e)!=n.count('\\end{%s}'%e): bad.append('环境不配对 '+e)
for e in ['definition','theorem','proposition','corollary']:
    if n.count('\\begin{%s}'%e)==1: bad.append(f'只有一个 {e}, 应改用 {e}single')
    if n.count('\\begin{%s}'%e)>1 and n.count('\\begin{%ssingle}'%e): bad.append(f'{e} 与 {e}single 混用')
strip=lambda g:re.sub(r'[\^_]\{(?:[^{}]|\{[^{}]*\})*\}','',g)
for i,l in enumerate(n.split('\n'),1):
    for m in re.finditer(r'(?<!\\)\$([^$]*)\$',l):
        if re.search(r'\\frac|\\lim|\\int',strip(m.group(1))) and not m.group(1).lstrip().startswith('\\displaystyle'): bad.append(f'第{i}行行内公式未以 displaystyle 开头: {m.group(0)[:50]}')
    if re.search(r'[\u4e00-\u9fff][，。：；]',l): pass
NL=n.split('\n')
for i,l in enumerate(NL[:-1]):
    if l=='\\end{center}' and NL[i+1]!='': bad.append(f'第{i+2}行: end{{center}} 后要空一行')
if '\\textnormal{(教材例' not in n: bad.append('没有教材例题标签')
p=[l for l in re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','',n,flags=re.S).split('\n') if len(re.sub(r'\$[^$]*\$|\\[a-z]+|[{}]','',l))>30]
s6=sum(1 for x in p if len(re.findall(r'[.;](?=\s|$)',re.sub(r'\$[^$]*\$','X',x)))>=6)
print(f'段数 {len(p)}, 六句以上的段 {s6}, 最长 {max(map(len,p)) if p else 0} 字符, 例题 {n.count(chr(92)+"begin{example}")}, 教材例题 {n.count(chr(92)+"textnormal{(教材例")}')
print('通过' if not bad else '\n'.join('[问题] '+x for x in bad))
