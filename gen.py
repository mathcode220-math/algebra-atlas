import itertools,subprocess,os
# توليد عوالم جبرية صغيرة: عملية ثنائية على {0,1,2} بجدول، وفحص خواصها
def props(t):
 n=3
 assoc=all(t[t[a][b]][c]==t[a][t[b][c]] for a in range(n) for b in range(n) for c in range(n))
 comm=all(t[a][b]==t[b][a] for a in range(n) for b in range(n))
 idem=all(t[a][a]==a for a in range(n))
 ident=any(all(t[e][a]==a and t[a][e]==a for a in range(n)) for e in range(n))
 return assoc,comm,idem,ident
import random
random.seed(7);seen={}
for _ in range(20000):
 t=[[random.randrange(3) for _ in range(3)] for _ in range(3)]
 p=props(t);seen.setdefault(p,0);seen[p]+=1
for p,c in sorted(seen.items(),key=lambda x:-x[1]):
 print('تجميعي',p[0],'تبديلي',p[1],'مربع نفسه',p[2],'محايد',p[3],':',c)
