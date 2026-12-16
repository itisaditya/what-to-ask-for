import re,json,glob
L=[];cur=None
for f in sorted(glob.glob('text/[1-6].txt')):
    for ln in open(f):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln[0]=='@': a=[q.strip() for q in ln[1:].split('|')]; cur=dict(id=a[0],fam=a[1],n=a[2],a=a[3],d=[]); L.append(cur)
        elif ln[0]=='.': m=re.match(r'\. (\d+) (\d+) (.+?) \| (.+)$',ln); cur['d'].append([int(m[1]),int(m[2]),m[3],m[4]])
        else:
            k,v=ln.split(':',1); v=v.strip()
            if k=='o': v=[q.strip() for q in v.split('|',1)]
            if k=='m': v=[[q.strip() for q in z.split('|',1)] for z in v.split(';;')]
            if k=='f': v=v.split()
            cur[k]=v
U={}
for ln in open('text/use.txt'):
    i,h,b=[q.strip() for q in ln.split(' | ')]; U[i]=[h,b]
assert set(U)=={q['id'] for q in L},set(U)^{q['id'] for q in L}
for q in L: q['u']=U[q['id']]
for ln in open('text/extra.txt'):
    i,w=[q.strip() for q in ln.split(' | ')]; [q for q in L if q['id']==i][0]['k']+=' '+w
assert len(L)==94 and all(len(q['d'])==4 for q in L); ids={q['id'] for q in L}; assert all(m[0] in ids for q in L for m in q['m']); json.dump(L,open('./looks.json','w'),ensure_ascii=False); print(len(L))
