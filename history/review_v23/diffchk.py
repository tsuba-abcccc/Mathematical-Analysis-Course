"""usage: python3 diffchk.py   比较 orig/main.tex 与 work/main.tex: 列出改动的行; 检查改动行的排版约定."""
import difflib,re,os
H=os.path.dirname(os.path.abspath(__file__))
a=open(H+'/orig/main.tex',encoding='utf-8').read().replace('\r\n','\n').split('\n')
b=open(H+'/work/main.tex',encoding='utf-8').read().replace('\r\n','\n').split('\n')
new=[]
for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if tag!='equal':
        print(f'{tag} 原{i1+1}-{i2} 新{j1+1}-{j2}: {b[j1][:80] if j2>j1 else a[i1][:80]}')
        new+= [(k+1,b[k]) for k in range(j1,j2)]
bad=[]
strip=lambda g:re.sub(r'[\^_]\{(?:[^{}]|\{[^{}]*\})*\}','',g)
for n,l in new:
    for x in ['，','。','（','）','：','；','！','？','\\dfrac','\\sum','\\prod','\\eqref']:
        if x in l: bad.append(f'新{n}行含 {x}')
    for m in re.finditer(r'(?<!\\)\$([^$]*)\$',l):
        if re.search(r'\\frac|\\lim|\\int',strip(m.group(1))) and not m.group(1).lstrip().startswith('\\displaystyle'): bad.append(f'新{n}行行内公式未以 displaystyle 开头: {m.group(0)[:40]}')
t='\n'.join(b)
lb=re.findall(r'\\label\{([^}]*)\}',t)
for l in set(lb):
    if lb.count(l)>1: bad.append('label 重名 '+l)
for r in set(re.findall(r'\\ref\{([^}]*)\}',t)):
    if r not in lb: bad.append('引用不存在 '+r)
for e in set(re.findall(r'\\begin\{(\w+\*?)\}',t)):
    if t.count('\\begin{%s}'%e)!=t.count('\\end{%s}'%e): bad.append('环境不配对 '+e)
print('通过' if not bad else '\n'.join('[问题] '+x for x in bad))
