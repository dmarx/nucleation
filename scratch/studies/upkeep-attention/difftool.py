# scratch/studies/upkeep-attention/difftool.py
import json, subprocess, difflib, re, sys
sys.path.insert(0,'.')
from classify import split, sections, is_dated, norm, DEF_FIELDS
import os
REPO=os.environ.get("REPO", ".")
cat=subprocess.Popen(["git","-C",REPO,"cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def get(sha):
    cat.stdin.write((sha+"\n").encode());cat.stdin.flush()
    h=cat.stdout.readline().decode().split()
    n=int(h[2]);d=cat.stdout.read(n);cat.stdout.read(1);return d.decode("utf-8","replace")
def wdiff(a,b):
    sm=difflib.SequenceMatcher(None,a.split(),b.split(),autojunk=False)
    A,B=a.split(),b.split();out=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!="equal": out.append((" ".join(A[i1:i2])," ".join(B[j1:j2])))
    return out
def change(r):
    to,tn=get(r["old"]),get(r["new"])
    fo,bo=split(to);fn,bn=split(tn)
    so=dict((h,t) for h,t in sections(bo) if not is_dated(h)); sn=dict((h,t) for h,t in sections(bn) if not is_dated(h))
    ch={}
    for f in DEF_FIELDS:
        a,b=norm(fo.get(f)),norm(fn.get(f))
        if a!=b: ch["field:"+f]=wdiff(a,b)
    for h in set(so)|set(sn):
        a,b=so.get(h),sn.get(h)
        if a!=b:
            if a is None: ch["+sec:"+h]=[("",b[:300])]
            elif b is None: ch["-sec:"+h]=[(a[:300],"")]
            else: ch["sec:"+h]=wdiff(a,b)
    return ch
