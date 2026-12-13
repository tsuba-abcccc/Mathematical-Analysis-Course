"""usage: python3 build.py TAG  编译 work/main.tex 三遍, 报错误/警告/Overfull/Underfull 及第三章各节起始页."""
import re,os,sys,subprocess,shutil
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1] if len(sys.argv)>1 else 'w'
D=f'/private/tmp/claude-501/s/183341555329/scratchpad/b22_{S}'; os.makedirs(D,exist_ok=True)
shutil.copy(H+'/work/main.tex',D+'/main.tex')
for i in range(3): subprocess.run(['/Library/TeX/texbin/xelatex','-interaction=nonstopmode','main.tex'],cwd=D,capture_output=True)
L=open(D+'/main.log',encoding='utf-8',errors='replace').read()
for l in L.split('\n'):
    if l.startswith('!') or 'Warning' in l or 'Overfull' in l or 'Underfull' in l or re.match(r'l\.\d+',l): print(l)
print(re.findall(r'Output written.*',L))
print('第三章各节起始页:',' '.join(f'{a}:{b}' for a,b in re.findall(r'section\}\{\\numberline \{(3\.\d+)\}.*?\}\{(\d+)\}\{section',open(D+'/main.toc',encoding='utf-8').read())))
print('PDF:',D+'/main.pdf')
