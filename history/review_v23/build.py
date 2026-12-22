"""usage: python3 build.py TAG [FILE]  编译 FILE (默认 work/main.tex) 三遍, 报错误/警告/Overfull/Underfull 及第三章各节起始页."""
import re,os,sys,subprocess,shutil
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1] if len(sys.argv)>1 else 'w'
F=sys.argv[2] if len(sys.argv)>2 else H+'/work/main.tex'
D=f'/private/tmp/claude-501/s/658626270366/scratchpad/b23_{S}'; os.makedirs(D,exist_ok=True)
shutil.copy(F,D+'/main.tex')
for i in range(3): subprocess.run(['/Library/TeX/texbin/xelatex','-interaction=nonstopmode','main.tex'],cwd=D,capture_output=True)
L=open(D+'/main.log',encoding='utf-8',errors='replace').read()
for l in L.split('\n'):
    if l.startswith('!') or 'Warning' in l or 'Overfull' in l or 'Underfull' in l or re.match(r'l\.\d+',l): print(l)
print(re.findall(r'Output written.*',L))
print('各节起始页:',' '.join(f'{a}:{b}' for a,b in re.findall(r'section\}\{\\numberline \{(\d\.\d+)\}.*?\}\{(\d+)\}\{section',open(D+'/main.toc',encoding='utf-8').read())))
print('PDF:',D+'/main.pdf')
