import re,sys,json,collections,numpy as np
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'site'
t,b=[Path(p).read_text(encoding='utf-8-sig') for p in sys.argv[1:]]
def clean(x):
 x=re.sub(r'\\(textbf|texttt|emph|mathrm|text|midrule|small|scriptsize|mathbf)\b','',x)
 return ' '.join(x.replace('{','').replace('}','').replace('\\','').replace('--','–').replace('``','“').replace("''","”").strip().split())
def keys(x):return [k.strip() for s in re.findall(r'\\citep\{([^}]+)',x) for k in s.split(',')]
def plain(x):return clean(re.sub(r'\\citep\{[^}]+\}', '',x)).replace(' .','.').replace(' ,',',')
S=[];C=[];T=[];R=[];sub=''
for i,x in enumerate(t.split(r'\section{')[1:]):
 S.append(x.split('}')[0])
 for n,l in enumerate(x.splitlines()):
  if l.startswith(r'\subsection{'):sub=l.split('{')[1].split('}')[0]
  if keys(l):C.append(dict(s=i,h=sub,k=keys(l),p=plain(l.replace('&',' · ')).strip(' ·')))
 for m in re.finditer(r'\\caption\{([^\n]+)\}\s*\\label\{tab:([^}]+)\}[^@]*?\\toprule(.*?)\\bottomrule',x,re.S):
  rows=[[plain(y) for y in z.split('&')] for z in m[3].split(r'\\') if z.strip() and plain(z)]
  T.append(dict(s=i,name=clean(m[1]),key=m[2],head=rows[0],r=rows[1:]))
  for row in rows[1:]:
   if len(row)!=len(rows[0]):print('width',len(T),row[:1])
print(len(T),len(C))
assert len(T)==87
groups=[
('Compute','workload|training|inference|computing|llm|gpu|scheduling'),
('Facility','cooling|heat|thermal|efficiency|hardware|pue'),
('Renewables','renewable|solar|wind|photovoltaic|curtail|clean energy'),
('Grid','grid|demand response|power system|dispatch|electricity market|ancillary'),
('Storage','storage|batter|ups|hydrogen'),
('Carbon','carbon|emission|climate|life.cycle|footprint|co2'),
('Planning','policy|planning|governance|capacity expansion|investment|regulat'),
('Security','cyber|intrusion|privacy|attack|security')]
flags='simulat|numerical|scenario|test system|test case;experiment|measurement|measured|empirical|observed;real.world|real data|actual data|historical|trace;pilot|field trial|deployed|hardware.in.the.loop|c.hil;baseline|benchmark|compar|outperform;uncertaint|sensitivity|confidence interval|robust;dataset|data set|open.source|github|publicly available;limitation|bias|shortcoming|drawback'.split(';')
def hits(a,x):return [j for j,p in enumerate(a) if re.search(r'\b(?:'+p+')',x,re.I)]
ids=collections.Counter()
docs=[];ab=[]
for z in re.split(r'^@\w+\{',b,flags=re.M)[1:]:
 k=z.split(',')[0];ids[k]+=1
 f={a.lower():clean(v) for a,v in re.findall(r'^\s*(\w+)\s*=\s*\{(.*?)\},?\s*$',z,re.M)}
 title=f['title'];a=f.get('abstract','').split('©')[0].strip();docs.append(title);ab.append(a)
 x=title+' '+a
 scores=[4*len(re.findall(r'\b(?:'+p+')',title,re.I))+len(re.findall(r'\b(?:'+p+')',a,re.I)) for _,p in groups]
 sentences=re.split(r'(?<=[.!?]) (?=[A-Z])',a)
 R.append(dict(id=len(R),key=k,uid=k+('-'+str(ids[k]) if ids[k]>1 else ''),title=title,y=int(f['year']),by=f['author'],venue=f.get('journal',f.get('booktitle',f.get('institution',''))),doi=f.get('doi',''),url=f.get('url',''),g=np.argsort(-np.array(scores),kind='stable')[:1].tolist()[0] if max(scores) else 8,tags=[i for i,v in enumerate(scores) if v] or [8],flags=hits(flags,a),has=bool(a),excerpt=max(sentences,key=lambda s:3*bool(re.search(r'\d[%]|\d\.\d',s))+2*bool(re.search('result|show|demonstrat|found|achiev',s,re.I))+bool(re.search('propose|study',s,re.I))),c=[j for j,m in enumerate(C) if k in m['k']]))
print(len(R),sum(bool(r['c']) for r in R),sum(r['has'] for r in R),set(keys(t))-set(ids))
print([(i,x['name'][:20]) for i,x in enumerate(T) if i in (5,35,58,68,84)])
print(collections.Counter(r['g'] for r in R),collections.Counter(r['y'] for r in R))
M={}
for i,x in enumerate(T):
 for j,row in enumerate(x['r']):
  M.setdefault(row[0],dict(name=row[0],refs=[],desc=''))['refs'].append([i,j])
for line in Path(__file__).with_name('terms.txt').read_text().splitlines():
 n,d,*p=line.split('|');m=M.setdefault(n,dict(name=n,refs=[]));m.update(desc=d,pat='|'.join(p))
def norm(x):return re.sub('[^a-z0-9]+',' ',x.lower().replace('centre','center').replace('isation','ization')).strip()
for i,m in enumerate(M.values()):
 m['id']=i;n=norm(m['name']);p=m.get('pat','') or re.escape(n).replace(r'\ ','.?')
 rx=re.compile(r'\b(?:'+p+r')s?\b',re.I)
 m['r']=[j for j,x in enumerate(docs) if rx.search(norm(x+' '+ab[j]))]
 m['c']=[j for j,x in enumerate(C) if rx.search(norm(x['p']))]
 m['related']=[u for u in M if u!=m['name'] and len(n)>3 and (n in norm(u) or (len(norm(u))>3 and norm(u) in n))]
def tokens(x):return set(re.findall('[a-z0-9]{2,}',x.lower()))-set('of to the an as on for from by in and or at is with using are this that we be it can has have was were will these their our also its into'.split())
def mat(xs,v):return np.array([[int(w in x) for w in v] for x in xs],float)
def unit(x):return x/np.maximum(np.linalg.norm(x,axis=1,keepdims=True),1e-10)
a=list(map(tokens,docs));z=list(map(tokens,ab));v=sorted(set.union(*a))
X,Y=mat(a,v),mat(z,v);idf=1+np.log((1+len(Y))/(1+Y.sum(0)))
dot=X@Y.T
for r in R:r['rank']=[]
for score in [dot,dot/np.maximum(1,X.sum(1)[:,None]+np.array(list(map(len,z)))-dot),unit(X)@unit(Y).T,unit(X*idf)@unit(Y*idf).T]:
 for j,r in enumerate(R):
  if r['has']:
   q=score[j].round(9);r['rank'].append(float(1+(q>q[j]).sum()+((q==q[j]).sum()-1)/2))
Z=unit(X*(1+np.log((1+len(X))/(1+X.sum(0)))))
U,D,_=np.linalg.svd(Z-Z.mean(0),full_matrices=False)
for j,r in enumerate(R):
 r['xy']=(U[j,:2]*D[:2]).round(5).tolist()
 r['near']=[[int(u),round(float(Z[j]@Z[u]),3)] for u in np.argsort(-(Z@Z[j])) if u!=j and Z[j]@Z[u]>0][:6]
 r['m']=[m['id'] for m in M.values() if j in m['r']]
data=dict(R=R,C=C,T=T,S=S,M=list(M.values()),G=[p for p,_ in groups]+['Other'],B=[keys(x) for x in re.findall(r'\\citep\{[^}]+\}',t)],patterns=groups,flags=flags)
(out/'data.js').write_text('const DATA='+json.dumps(data,ensure_ascii=False),encoding='utf8')
print(len(M),len(data['B']),[r['key'] for r in R if r['c'] and not r['m']])
