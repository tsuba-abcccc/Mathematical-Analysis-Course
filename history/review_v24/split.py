"""usage: python3 split.py   把 main_v23.tex 按节拆到 orig/ 和 work/ (sec_pre.tex, sec_1.1.tex, ...). 章标题和章首段归入该章第一节."""
import os,re
H=os.path.dirname(os.path.abspath(__file__))
L=open(H+'/main_v23.tex','rb').read().split(b'\n')
pts=[];ch=0;sec=0;pend=None
for i,l in enumerate(L):
    if l.startswith(b'\\chapter{'): ch+=1;sec=0;pend=i
    elif l.startswith(b'\\section{'):
        sec+=1; pts.append((pend if pend is not None else i, f'{ch}.{sec}')); pend=None
names=['pre']+[n for _,n in pts]; starts=[0]+[s for s,_ in pts]+[len(L)]
for k,n in enumerate(names):
    b=b'\n'.join(L[starts[k]:starts[k+1]])+(b'\n' if k<len(names)-1 else b'')
    for d in ('orig','work'): open(f'{H}/{d}/sec_{n}.tex','wb').write(b)
open(H+'/order.txt','w').write('\n'.join(names))
print(len(names),'pieces')
