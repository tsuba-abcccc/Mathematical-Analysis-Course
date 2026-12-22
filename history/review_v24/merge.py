"""usage: python3 merge.py [orig|work]  按 order.txt 拼接, 输出 work/main.tex (或 orig/main.tex)."""
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); d=sys.argv[1] if len(sys.argv)>1 else 'work'
b=b''.join(open(f'{H}/{d}/sec_{n}.tex','rb').read() for n in open(H+'/order.txt').read().split())
open(f'{H}/{d}/main.tex','wb').write(b); print(len(b),'bytes ->',d+'/main.tex')
