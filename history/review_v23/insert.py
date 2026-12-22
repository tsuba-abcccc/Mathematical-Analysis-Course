"""usage: python3 insert.py BASE OUT [ID ...]
把 add/*.tex 中的补写片段插入 BASE, 写到 OUT. 只给 ID 时只插这些片段.
片段文件第一行: %% ANCHOR: <BASE 中唯一的一整行, 原样>
第二行: %% MODE: before 或 after (插在该行之前或之后)
其余是要插入的 LaTeX. 插入的行用 LF; BASE 原有的行尾不变."""
import sys,os,glob
H=os.path.dirname(os.path.abspath(__file__))
base,out=sys.argv[1],sys.argv[2]; only=set(sys.argv[3:])
raw=open(base,'rb').read().decode('utf-8')
lines=raw.split('\n')  # 保留 \r
key=[l.rstrip('\r') for l in lines]
ins={}
bad=0
for f in sorted(glob.glob(H+'/add/*.tex')):
    i=os.path.basename(f)[:-4]
    if only and i not in only: continue
    t=open(f,encoding='utf-8').read().replace('\r\n','\n').split('\n')
    if not (t[0].startswith('%% ANCHOR: ') and t[1].startswith('%% MODE: ')):
        print(f'[问题] {i}: 前两行格式不对'); bad=1; continue
    a=t[0][len('%% ANCHOR: '):]; m=t[1][len('%% MODE: '):].strip()
    n=[k for k,l in enumerate(key) if l==a]
    if len(n)!=1: print(f'[问题] {i}: 锚行在 BASE 中出现 {len(n)} 次: {a[:60]}'); bad=1; continue
    body=t[2:]
    while body and body[-1]=='': body.pop()
    while body and body[0]=='': body.pop(0)
    body=['']+body+['']  # 前后各留一个空行, 防止与相邻段落粘连
    pos=n[0] if m=='before' else n[0]+1
    ins.setdefault(pos,[]).extend(body)
    print(f'{i}: 插在第 {pos+1} 行{"之前" if m=="before" else "(锚行之后)"}, {len(body)} 行')
res=[]
for k,l in enumerate(lines):
    if k in ins: res.extend(ins[k])
    res.append(l)
if len(lines) in ins: res.extend(ins[len(lines)])
open(out,'w',encoding='utf-8',newline='').write('\n'.join(res))
sys.exit(bad)
