import re,sys,glob,difflib,unicodedata
P='/tmp/claude-0/s/050015275126/scratchpad/'
def norm(s):
    s=unicodedata.normalize('NFKC',s)
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('–','-').replace('—','-').replace('−','-')
    return s
def load(path):
    lines=open(path,encoding='utf-8',errors='replace').read().split('\n')
    out=[];pos=[]
    for i,l in enumerate(lines,1):
        l=norm(l).strip()
        if not l: continue
        if out and out[-1].endswith('-') :
            # keep both variants: drop hyphen
            out[-1]=out[-1][:-1]; pos[-1]=pos[-1]
            w=l
            out.append(w); pos.append(i); 
            out[-2]=out[-2]+'\x00'  # marker joined without space
        else:
            out.append(l); pos.append(i)
    text='';idx=[]
    for l,i in zip(out,pos):
        if l.endswith('\x00'):
            l=l[:-1]; seg=l
        else: seg=l+' '
        text+=seg; idx+= [i]*len(seg)
    text2=re.sub(r'\s+',' ',text)
    # rebuild idx roughly
    return text,idx
src={'jw':load(P+'ymsrc/jw/jw.txt'),'assess':load(P+'ymsrc/assess/assess.txt')}
def detex(q):
    q=q.replace('\\,','').replace('\\ ',' ').replace('~',' ')
    q=re.sub(r'\\"\{?([a-zA-Z])\}?',lambda m:{'o':'ö','u':'ü','a':'ä'}.get(m.group(1),m.group(1)),q)
    q=q.replace("\\'e",'é')
    q=q.replace('---','-').replace('--','-')
    q=re.sub(r'\\(emph|textit|textbf)\{([^}]*)\}',r'\2',q)
    return norm(q)
for f in sorted(glob.glob(P+'ymreview/paper/sec-*.tex')):
    t=open(f).read()
    for m in re.finditer(r"``(.*?)''",t,re.S):
        ln=t[:m.start()].count('\n')+1
        q=detex(re.sub(r'\s+',' ',m.group(1)))
        frags=[x.strip(' ,.;:()') for x in re.split(r'\\ldots|\$[^$]*\$|\\cite\{[^}]*\}|\[[0-9, ]+\]',q)]
        frags=[x for x in frags if len(x.split())>=2]
        if not frags: continue
        res=[]
        for fr in frags:
            hit=None
            for k,(text,idx) in src.items():
                p=text.find(fr)
                if p<0:
                    p=text.lower().find(fr.lower()); cs='(case differs)' if p>=0 else ''
                else: cs=''
                if p>=0: hit=(k,idx[p],cs); break
            if hit: res.append('OK %s:%d %s | %s'%(hit[0],hit[1],hit[2],fr[:70]))
            else:
                best=(0,None)
                for k,(text,idx) in src.items():
                    key=' '.join(fr.split()[:3]); 
                    for mm in re.finditer(re.escape(key[:14]),text):
                        cand=text[mm.start():mm.start()+len(fr)+30]
                        r=difflib.SequenceMatcher(None,fr,cand[:len(fr)]).ratio()
                        if r>best[0]: best=(r,(k,idx[mm.start()],cand))
                    # also tail anchor
                    key2=fr[-14:]
                    for mm in re.finditer(re.escape(key2),text):
                        st=max(0,mm.end()-len(fr)-30); cand=text[st:mm.end()]
                        r=difflib.SequenceMatcher(None,fr,cand[-len(fr):]).ratio()
                        if r>best[0]: best=(r,(k,idx[st],cand))
                res.append('MISS | PAPER: %s\n      BEST(%.2f): %s'%(fr,best[0],best[1]))
        print('%s:%d'%(f.split('/')[-1],ln)); 
        for r in res: print('   ',r)
