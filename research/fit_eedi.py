# Rasch fit on Eedi NeurIPS 2020 task 1/2: per-question difficulty, per-student ability,
# then per-subject success for a median student, overall and for students aged <=11 (born >= 2008-09-01).
import csv,sys,json,ast,numpy as np,time
D=sys.argv[1];out=sys.argv[2];t0=time.time()
LEAF={'202':'Place value','213':'Rounding to nearest 10/100','214':'Rounding to decimal places','222':'Ordering decimals','223':'Add/subtract decimals',
 '224':'Multiply/divide decimals','225':'Fractions of an amount','226':'Equivalent fractions','227':'Simplifying fractions','228':'Ordering fractions',
 '229':'Mixed numbers and improper fractions','230':'Add/subtract fractions','231':'Multiplying fractions','232':'Dividing fractions',
 '237':'Fractions to decimals','41':'Basic money','1982':'Mixed operation fractions'}
qsub={}
for r in csv.DictReader(open(D+'/metadata/question_metadata_task_1_2.csv',encoding='utf-8')):
    qsub[int(r['QuestionId'])]=[str(x) for x in ast.literal_eval(r['SubjectId'])]
young=set()
for r in csv.DictReader(open(D+'/metadata/student_metadata_task_1_2.csv',encoding='utf-8')):
    if r['DateOfBirth'] and r['DateOfBirth']>='2008-09-01': young.add(int(r['UserId']))
Q=[];U=[];Y=[]
with open(D+'/train_data/train_task_1_2.csv',encoding='utf-8',newline='') as fh:
    next(fh)
    for line in fh:
        q,u,_,c,*_=line.split(',');Q.append(int(q));U.append(int(u));Y.append(c=='1')
Q=np.array(Q,np.int32);U=np.array(U,np.int32);Y=np.array(Y,float)
print('rows',len(Y),'load s',round(time.time()-t0))
nq=Q.max()+1;nu=U.max()+1;a=np.zeros(nu);b=np.zeros(nq)
sig=lambda x:1/(1+np.exp(-np.clip(x,-30,30)))
for it in range(40):
    p=sig(a[U]-b[Q]);a+=np.clip((np.bincount(U,Y-p,nu)-0.5*a)/(np.bincount(U,p*(1-p),nu)+0.5),-1,1)
    p=sig(a[U]-b[Q]);b+=np.clip((-np.bincount(Q,Y-p,nq)-0.5*b)/(np.bincount(Q,p*(1-p),nq)+0.5),-1,1)
seen=np.bincount(U,minlength=nu)>0
medA=float(np.median(a[seen]));yi=np.array(sorted(u for u in young if u<nu and seen[u]));medY=float(np.median(a[yi]))
print('fit s',round(time.time()-t0),'median ability all',round(medA,3),'young',round(medY,3),'young students',len(yi))
qcount=np.bincount(Q,minlength=nq);isY=np.zeros(nu,bool);isY[yi]=True
res={'source':'Eedi NeurIPS 2020 Education Challenge, task 1/2 training data (CC BY-NC-ND 4.0)','rows':int(len(Y)),'young_rule':'born on or after 2008-09-01 (aged 11 or under in Sept 2019)',
     'young_students':int(len(yi)),'subjects':{}}
yrow=isY[U]
for sid,name in LEAF.items():
    qs=np.array([q for q,ss in qsub.items() if sid in ss and q<nq and qcount[q]>0])
    if not len(qs): continue
    mask=np.isin(Q,qs);w=qcount[qs]
    pA=float(np.average(sig(medA-b[qs]),weights=w));pY=float(np.average(sig(medY-b[qs]),weights=w))
    res['subjects'][sid]={'name':name,'questions':int(len(qs)),'answers':int(mask.sum()),'young_answers':int((mask&yrow).sum()),
        'raw_acc':round(float(Y[mask].mean()),3),'raw_acc_young':round(float(Y[mask&yrow].mean()),3) if (mask&yrow).any() else None,
        'p_median_student':round(pA,3),'p_median_young':round(pY,3)}
    print(sid,res['subjects'][sid])
json.dump(res,open(out,'w'),indent=1)
