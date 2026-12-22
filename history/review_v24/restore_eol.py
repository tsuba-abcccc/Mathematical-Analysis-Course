"""usage: python3 restore_eol.py   对 work/ 各节: 与 orig/ 内容相同的行恢复原来的行尾 (CRLF/LF), 使 git diff 只显示真正的改动."""
import difflib,os
H=os.path.dirname(os.path.abspath(__file__))
for n in open(H+'/order.txt').read().split():
    A=open(f'{H}/orig/sec_{n}.tex','rb').read().split(b'\n'); B=open(f'{H}/work/sec_{n}.tex','rb').read().split(b'\n')
    sa=[l.rstrip(b'\r') for l in A]; sb=[l.rstrip(b'\r') for l in B]; out=list(B)
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,sa,sb,autojunk=False).get_opcodes():
        if tag=='equal': out[j1:j2]=A[i1:i2]
    open(f'{H}/work/sec_{n}.tex','wb').write(b'\n'.join(out))
