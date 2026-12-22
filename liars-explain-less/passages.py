import re,json,random
exec(open('passages_where.py').read())
out={}
for k,(who,subj,f,l0,l1,lab,kw,n) in R.items():
    L=open('SOURCES/'+f,errors='ignore').read().split('\n')[l0-1:(l1 or None)]
    L=[re.sub(r'\s+',' ',x).strip() for x in L if x.strip()]
    w=[len(x.split()) for x in L]; s=[]; act=False
    lab2=lab.replace('^\\s*','')
    other=r'(Vyshinsky|V\s?yshinsky|President|[A-Z][A-Za-z]{3,}):' if f.startswith('m3') else r'(Mr|Air|Chairman|Colonel|General|Dr)\.? ?[A-Z][A-Za-z]+\.'
    for x in L:
        if re.search(lab2,x,re.I): act=True
        elif re.search(other,x): act=False
        s.append((5*len(re.findall(kw,x,re.I))+len(x.split())/20) if act else 0)
    best=(-1,0,0); j=0; tot=0; sc=0
    for i in range(len(L)):
        while j<len(L) and tot<n: tot+=w[j]; sc+=s[j]; j+=1
        if sc>best[0]: best=(sc,i,j)
        tot-=w[i]; sc-=s[i]
        if j>=len(L): break
    t='\n'.join(L[best[1]:best[2]]); out[k]=t
    if k in ('R5b','R6b','R10a','R10b'): print(k,who,len(t.split()),len(re.findall(lab,t,re.I|re.M)),t[:80])
cs=[f'V{i:02d}' for i in range(1,len(R)+1)]; random.Random(11).shuffle(cs); codes=dict(zip(R,cs))
files={0:[],1:[],2:[],3:[]}
for k in R:
    num=int(re.search(r'\d+',k).group()); g=(0 if num%2 else 2)+(k[-1]=='b'); files[g].append(k)
for g,ks in files.items():
    ks.sort(key=lambda k:codes[k])
    open(f'OUT/raw_{g}.txt','w').write('\n\n'.join(f'##### {codes[k]}\nWITNESS: {R[k][0]}\nSUBJECT: {R[k][1]}\n{out[k]}' for k in ks))
    print(g,ks)
json.dump({k:[codes[k],R[k][0],R[k][1],R[k][2]] for k in R},open('SOURCES/codes.json','w'),indent=1)
json.dump(out,open('SOURCES/passages.json','w'))
