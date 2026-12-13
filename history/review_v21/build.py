"""usage: python3 build.py TAG   全书编译三遍 (前文 + work/ 中已有的 3.4–3.10 节). TAG 用来区分编译目录 (如 3.5), 可以并行."""
import re,os,sys,subprocess
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1] if len(sys.argv)>1 else 'all'
D=f'/private/tmp/claude-501/s/183341555329/scratchpad/b21_{S}'; os.makedirs(D,exist_ok=True)
SECS=['3.4','3.5','3.6','3.7','3.8','3.9','3.10']
buf=open(f'{H}/orig/head_to_3.3.tex',encoding='utf-8').read(); parts=[('前文',1,buf.count('\n'))]
for s in SECS:
    p=f'{H}/work/sec_{s}.tex'
    if not os.path.exists(p): continue
    t=open(p,encoding='utf-8').read()
    if not t.endswith('\n'): t+='\n'
    a=buf.count('\n')+1; buf+=t; parts.append(('sec_'+s,a,buf.count('\n')))
buf+=open(f'{H}/orig/99_end.tex',encoding='utf-8').read()
open(D+'/main.tex','w',encoding='utf-8').write(buf)
for i in range(3): subprocess.run(['/Library/TeX/texbin/xelatex','-interaction=nonstopmode','main.tex'],cwd=D,capture_output=True)
L=open(D+'/main.log',encoding='utf-8',errors='replace').read()
def w(n):
    for s,a,b in parts:
        if a<=n<=b: return f'{s} 第{n-a+1}行'
    return str(n)
for l in L.split('\n'):
    if l.startswith('!') or 'undefined' in l or 'LaTeX Warning' in l: print(l)
    x=re.match(r'l\.(\d+)',l)
    if x: print('   在',w(int(x.group(1))),l[:100])
    x=re.search(r'(Overfull|Underfull).*lines? (\d+)',l)
    if x: print(w(int(x.group(2))),l)
    elif 'Overfull' in l or 'Underfull' in l: print(l)
print(re.findall(r'Output written.*',L))
print('第三章各节起始页:',' '.join(f'{a}:{b}' for a,b in re.findall(r'section\}\{\\numberline \{(3\.\d+)\}.*?\}\{(\d+)\}\{section',open(D+'/main.toc',encoding='utf-8').read())))
print('PDF:',D+'/main.pdf')
