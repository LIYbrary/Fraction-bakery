import csv,sys,collections
d=sys.argv[1]
names={r['MisconceptionId']:r['MisconceptionName'] for r in csv.DictReader(open(d+'/misconception_mapping.csv',encoding='utf-8'))}
subj=collections.Counter();mc=collections.Counter();msub=collections.defaultdict(collections.Counter)
KEY=('fraction','decimal','place value','rounding','money','mixed number','improper','equivalent','simplif')
for r in csv.DictReader(open(d+'/train.csv',encoding='utf-8')):
    s=r['SubjectName']
    if not any(k in s.lower() for k in KEY):continue
    subj[s]+=1
    for L in 'ABCD':
        m=r[f'Misconception{L}Id']
        if m: m=str(int(float(m)));mc[m]+=1;msub[m][s]+=1
print('QUESTIONS PER SUBJECT');[print(f'{n:4d} {s}') for s,n in subj.most_common()]
print('\nTOP MISCONCEPTIONS (distractors tagged)')
for m,n in mc.most_common(70): print(f'{n:3d} [{m}] {names[m]}  <- {msub[m].most_common(1)[0][0]}')
