import random,collections
random.seed(11);n=4
def props(t):
 assoc=all(t[t[a][b]][c]==t[a][t[b][c]] for a in range(n) for b in range(n) for c in range(n))
 comm=all(t[a][b]==t[b][a] for a in range(n) for b in range(n))
 idem=all(t[a][a]==a for a in range(n))
 ident=any(all(t[e][a]==a and t[a][e]==a for a in range(n)) for e in range(n))
 return assoc,comm,idem,ident
cnt=collections.Counter();N=200000
for _ in range(N):
 t=[[random.randrange(n) for _ in range(n)] for _ in range(n)]
 cnt[props(t)]+=1
print('عينة',N)
for p,c in sorted(cnt.items(),key=lambda x:-x[1])[:8]:print(p,c)
print('كاملة الخواص',cnt[(True,True,True,True)])
