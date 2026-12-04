import re,glob
P='/tmp/claude-0/s/050015275126/scratchpad/ymreview/paper/'
T={f.split('/')[-1]:open(f).read() for f in sorted(glob.glob(P+'sec-*.tex'))}
allt='\n'.join(T.values())
envs={}
for m in re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|definition)\}(.*?)\\end\{\1\}',allt,re.S):
    b=m.group(2); lab=re.search(r'\\label\{([^}]*)\}',b)
    if lab:
        items=re.split(r'\\item',b)[1:]
        envs[lab.group(1)]=(m.group(1),[re.sub(r'\s+',' ',i)[:170] for i in items])
print('ENVS',{k:len(v[1]) for k,v in envs.items()})
rom=['i','ii','iii','iv','v','vi','vii','viii']
for fn,t in T.items():
    for m in re.finditer(r'\\ref\{([^}]*)\}\(([ivx]+|[a-z])\)',t):
        lab,part=m.group(1),m.group(2); ln=t[:m.start()].count('\n')+1
        ctx=re.sub(r'\s+',' ',t[max(0,m.start()-110):m.end()+90])
        e=envs.get(lab)
        if not e: print('NOENV',fn,ln,lab,part); continue
        idx=rom.index(part) if part in rom else ord(part)-97
        st='OK' if idx<len(e[1]) else 'MISSING-PART'
        print('%s %s:%d %s(%s) of %d\n   CITE: %s\n   ITEM: %s'%(st,fn,ln,lab,part,len(e[1]),ctx,e[1][idx] if idx<len(e[1]) else '-'))
print('=====HYP LISTS')
for fn,t in T.items():
    for i,l in enumerate(t.split('\n'),1):
        if re.search(r'\bE[1-9]\b',l) and re.search(r'use|assum|hypoth|given|rest|need|E[1-9] (to|and)|, ?E[1-9]',l) and fn!='sec-givens.tex' or (fn=='sec-givens.tex' and i>=199 and re.search(r'\bE[1-9]\b',l)):
            print('%s:%d: %s'%(fn,i,l[:230]))
