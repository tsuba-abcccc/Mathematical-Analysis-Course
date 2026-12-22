"""usage: python3 build.py TAG   合并 work/ 各节为全书, 在独立目录编译三遍, 报错误/警告/Overfull/Underfull 及各节起始页. TAG 用自己负责的组名, 避免互相覆盖."""
import re,os,sys,subprocess
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1] if len(sys.argv)>1 else 'w'
D=f'/private/tmp/claude-501/s/658626270366/scratchpad/b24_{S}'; os.makedirs(D,exist_ok=True)
b=b''.join(open(f'{H}/work/sec_{n}.tex','rb').read() for n in open(H+'/order.txt').read().split())
open(D+'/main.tex','wb').write(b)
for i in range(3): subprocess.run(['/Library/TeX/texbin/xelatex','-interaction=nonstopmode','main.tex'],cwd=D,capture_output=True)
L=open(D+'/main.log',encoding='utf-8',errors='replace').read()
for l in L.split('\n'):
    if l.startswith('!') or 'Warning' in l or 'Overfull' in l or 'Underfull' in l or re.match(r'l\.\d+',l): print(l)
print(re.findall(r'Output written.*',L))
print('各节起始页:',' '.join(f'{a}:{b}' for a,b in re.findall(r'section\}\{\\numberline \{(\d\.\d+)\}.*?\}\{(\d+)\}\{section',open(D+'/main.toc',encoding='utf-8').read())))
print('PDF:',D+'/main.pdf  (行号对应 main.tex 合并稿; 用 grep 在 work/sec_*.tex 中定位)')
