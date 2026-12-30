import itertools,collections,json
n=3
def props(t):
 assoc=all(t[t[a][b]][c]==t[a][t[b][c]] for a in range(n) for b in range(n) for c in range(n))
 comm=all(t[a][b]==t[b][a] for a in range(n) for b in range(n))
 idem=all(t[a][a]==a for a in range(n))
 ident=[e for e in range(n) if all(t[e][a]==a and t[a][e]==a for a in range(n))]
 return assoc,comm,idem,bool(ident)
cnt=collections.Counter();rare=[]
for flat in itertools.product(range(n),repeat=n*n):
 t=[flat[i*n:(i+1)*n] for i in range(n)]
 p=props(t);cnt[p]+=1
 if all(p):rare.append(flat)
print('المجموع',sum(cnt.values()))
for p,c in sorted(cnt.items(),key=lambda x:-x[1]):print(p,c)
print('العوالم الكاملة الخواص',len(rare))
for r in rare:print(r)
json.dump({'counts':{str(k):v for k,v in cnt.items()},'rare':rare},open('/home/hatch/workspace/maude/atlas3.json','w'))
