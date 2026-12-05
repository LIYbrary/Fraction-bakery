# Fit per-skill priors from ASSISTments 2009-10 (first attempts on original problems only).
import csv,sys,json,collections,numpy as np
f,out=sys.argv[1],sys.argv[2]
SK={'AS_FRAC':'Addition and Subtraction Fractions','MUL_FRAC':'Multiplication Fractions','DIV_FRAC':'Division Fractions',
    'ORD_FRAC':'Ordering Fractions','CONV':'Conversion of Fraction Decimals Percents','ORD_DEC':'Ordering Positive Decimals',
    'AS_DEC':'Addition and Subtraction Positive Decimals','MD_DEC':'Multiplication and Division Positive Decimals',
    'ROUND':'Rounding','NUMLINE':'Number Line'}
rows=[]
with open(f,encoding='latin-1',newline='') as fh:
    for r in csv.DictReader(fh):
        if r['original']!='1':continue
        rows.append((r['user_id'],int(r['order_id']),r['skill_name'] or 'NA',int(r['correct']=='1')))
# 1) Rasch (1PL): P(correct)=sigmoid(ability_u - b_skill), fitted on ALL skills so abilities are well estimated.
users={u:i for i,u in enumerate(sorted({r[0] for r in rows}))}
skills={s:i for i,s in enumerate(sorted({r[2] for r in rows}))}
U=np.array([users[r[0]] for r in rows]);K=np.array([skills[r[2]] for r in rows]);Y=np.array([r[3] for r in rows],float)
a=np.zeros(len(users));b=np.zeros(len(skills))
sig=lambda x:1/(1+np.exp(-np.clip(x,-30,30)))
for it in range(200):  # alternating damped Newton steps, ridge keeps abilities finite for all-right/all-wrong students
    p=sig(a[U]-b[K]);a+=np.clip((np.bincount(U,Y-p,len(a))-0.5*a)/(np.bincount(U,p*(1-p),len(a))+0.5),-1,1)
    p=sig(a[U]-b[K]);b+=np.clip((-np.bincount(K,Y-p,len(b))-0.01*b)/(np.bincount(K,p*(1-p),len(b))+0.01),-1,1)
    m=b.mean();b-=m;a-=m
p=sig(a[U]-b[K])
ll=np.mean(Y*np.log(p)+(1-Y)*np.log(1-p))
res={'source':'ASSISTments 2009-10 skill builder (corrected, collapsed); first attempts on original problems','rasch_loglik_per_row':round(float(ll),4),
     'median_ability':round(float(np.median(a)),3),'skills':{}}
# 2) BKT per mapped skill: grid search over (L0,T,G,S) with vectorised forward pass, sequences = (user, skill) in order_id order.
grid=np.array([(l0,t,g,s) for l0 in np.arange(.05,.96,.1) for t in np.arange(.02,.42,.04) for g in np.arange(.05,.36,.05) for s in np.arange(.05,.31,.05)])
for key,name in SK.items():
    seqs=collections.defaultdict(list)
    for r in rows:
        if r[2]==name: seqs[r[0]].append((r[1],r[3]))
    L0,T,G,Sl=grid.T;tot=np.zeros(len(grid));n=0
    for sq in seqs.values():
        sq.sort();L=L0.copy()
        for _,y in sq:
            pc=np.clip(L*(1-Sl)+(1-L)*G,1e-6,1-1e-6)
            tot+=np.log(np.where(y,pc,1-pc));n+=1
            post=np.where(y,L*(1-Sl)/pc,L*Sl/(1-pc));L=post+(1-post)*T
    best=grid[np.nanargmax(tot)];i=skills[name]
    acc=float(Y[K==i].mean());p_avg=float(sig(np.median(a)-b[i]))
    res['skills'][key]={'name':name,'rows':int((K==i).sum()),'students':len(seqs),'raw_acc':round(acc,3),
        'rasch_b':round(float(b[i]),3),'p_avg_student':round(p_avg,3),
        'bkt':{k:round(float(v),2) for k,v in zip(('L0','T','G','S'),best)},'bkt_loglik_per_row':round(float(np.nanmax(tot)/n),4)}
    print(key,res['skills'][key])
json.dump(res,open(out,'w'),indent=1)
