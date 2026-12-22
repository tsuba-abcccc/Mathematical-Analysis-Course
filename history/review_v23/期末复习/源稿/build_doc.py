"""usage: python3 build_doc.py NAME   编译 review/NAME.tex 三遍 (与 review/head.tex 同目录; 若有 ../work/main.aux 的副本 main.aux, 可用 \\externaldocument[讲义-]{main} 引用讲义的 label). 报错误/警告/Overfull/Underfull 和页数."""
import re,os,sys,subprocess,shutil
H=os.path.dirname(os.path.abspath(__file__)); N=sys.argv[1]
D=f'/private/tmp/claude-501/s/658626270366/scratchpad/doc_{N}'; os.makedirs(D,exist_ok=True)
for f in os.listdir(H):
    if f.endswith('.tex') or f=='main.aux': shutil.copy(os.path.join(H,f),D)
for i in range(3): subprocess.run(['/Library/TeX/texbin/xelatex','-interaction=nonstopmode',N+'.tex'],cwd=D,capture_output=True)
L=open(f'{D}/{N}.log',encoding='utf-8',errors='replace').read()
for l in L.split('\n'):
    if l.startswith('!') or 'Warning' in l or 'Overfull' in l or 'Underfull' in l or re.match(r'l\.\d+',l): print(l)
print(re.findall(r'Output written.*',L)); print('PDF:',f'{D}/{N}.pdf')
