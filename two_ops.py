import random,collections
random.seed(3);n=3
def ringlike(add,mul):
 # جمع زمرة تبديلية، ضرب تجميعي، توزيع
 def assoc(t):return all(t[t[a][b]][c]==t[a][t[b][c]] for a in range(n) for b in range(n) for c in range(n))
 def comm(t):return all(t[a][b]==t[b][a] for a in range(n) for b in range(n))
 ident=[e for e in range(n) if all(add[e][a]==a and add[a][e]==a for a in range(n))]
 if not(assoc(add) and comm(add) and ident):return False
 e=ident[0]
 if not all(any(add[a][b]==e for b in range(n)) for a in range(n)):return False
 if not assoc(mul):return False
 return all(mul[a][add[b][c]]==add[mul[a][b]][mul[a][c]] and mul[add[b][c]][a]==add[mul[b][a]][mul[c][a]] for a in range(n) for b in range(n) for c in range(n))
cnt=0;N=200000
for _ in range(N):
 add=[[random.randrange(n) for _ in range(n)] for _ in range(n)]
 mul=[[random.randrange(n) for _ in range(n)] for _ in range(n)]
 if ringlike(add,mul):cnt+=1
print('عينة',N,'حلقات',cnt)

# بناء مقصود: الأعداد modulo 3
add=[[(a+b)%3 for b in range(3)] for a in range(3)]
mul=[[(a*b)%3 for b in range(3)] for a in range(3)]
print('Z3 حلقة؟',ringlike(add,mul))
