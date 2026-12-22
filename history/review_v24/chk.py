"""usage: python3 chk.py X.Y [X.Y ...]   比较 orig/sec_X.Y.tex 与 work/sec_X.Y.tex: 列出改动, 检查改动行的排版约定, label 不得增删, 环境配对; 再对合并后的全书查 label 重名和未定义引用."""
import difflib,re,os,sys,subprocess
H=os.path.dirname(os.path.abspath(__file__))
rd=lambda p:open(p,encoding='utf-8').read().replace('\r\n','\n')
strip=lambda g:re.sub(r'[\^_]\{(?:[^{}]|\{[^{}]*\})*\}','',g)
bad=[]
for s in sys.argv[1:]:
    a=rd(f'{H}/orig/sec_{s}.tex').split('\n'); b=rd(f'{H}/work/sec_{s}.tex').split('\n')
    new=[];nchg=0
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if tag!='equal': nchg+=1; new+=[(k+1,b[k]) for k in range(j1,j2)]
    print(f'{s}: {nchg} 处改动, 新增或改写 {len(new)} 行; 字数 {len("".join(a))}→{len("".join(b))} ({len("".join(b))/max(1,len("".join(a)))*100:.0f}%)')
    for n,l in new:
        for x in ['，','。','（','）','：','；','！','？','\\dfrac','\\sum','\\prod','\\eqref','\\tag']:
            if x in l: bad.append(f'{s} 新{n}行含 {x}')
        if re.search(r'(?<![\\a-zA-Z])\?|！|!(?!\])',re.sub(r'\$[^$]*\$','',l)) and '?' in l: bad.append(f'{s} 新{n}行有问号')
        for m in re.finditer(r'(?<!\\)\$([^$]*)\$',l):
            if re.search(r'\\frac|\\lim|\\int',strip(m.group(1))) and not m.group(1).lstrip().startswith('\\displaystyle'): bad.append(f'{s} 新{n}行行内公式未以 displaystyle 开头: {m.group(0)[:40]}')
    la=re.findall(r'\\label\{([^}]*)\}','\n'.join(a)); lb=re.findall(r'\\label\{([^}]*)\}','\n'.join(b))
    if sorted(la)!=sorted(lb): bad.append(f'{s} label 有增删: 少 {set(la)-set(lb)} 多 {set(lb)-set(la)}')
    for env in ['example','theorem','definition','cnproof','cnsolution']:
        ca,cb=len(re.findall(r'\\begin\{%s\}'%env,'\n'.join(a))),len(re.findall(r'\\begin\{%s\}'%env,'\n'.join(b)))
        if env in('example','theorem','definition') and ca!=cb: bad.append(f'{s} {env} 个数 {ca}→{cb}')
    tb='\n'.join(b)
    for e in set(re.findall(r'\\begin\{(\w+\*?)\}',tb)):
        if tb.count('\\begin{%s}'%e)!=tb.count('\\end{%s}'%e): bad.append(f'{s} 环境不配对 {e}')
names=open(H+'/order.txt').read().split()
t=''.join(rd(f'{H}/work/sec_{n}.tex') for n in names)
lb=re.findall(r'\\label\{([^}]*)\}',t)
for l in set(lb):
    if lb.count(l)>1: bad.append('label 重名 '+l)
for r in set(re.findall(r'\\ref\{([^}]*)\}',t)):
    if r not in lb: bad.append('引用不存在 '+r)
print('通过' if not bad else '\n'.join('[问题] '+x for x in bad))
