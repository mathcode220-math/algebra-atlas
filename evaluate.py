# تقييم القوانين الفريدة على مكتبة العوالم وحسم العلاقات الكاذبة
import itertools,random
random.seed(2)
def exprs(ops):
 if ops==0:
  yield from ['x','y','z'];return
 for a in range(ops):
  b=ops-1-a
  for op in ['+','*']:
   for l in exprs(a):
    for r in exprs(b):
     yield f'({l}{op}{r})'
all_e=set()
for o in range(3):all_e.update(exprs(o))
laws=set((l,r) for l in all_e for r in all_e if l<r)
def variants(law):
 l,r=law;out=set()
 for perm in itertools.permutations('xyz'):
  m=dict(zip('xyz',perm))
  def tr(s,swap):
   s=''.join(m.get(c,c) for c in s)
   return s.translate(str.maketrans('+*','*+')) if swap else s
  for swap in [False,True]:
   out.add(tuple(sorted((tr(l,swap),tr(r,swap)))))
 return out
uniq=[];seen=set()
for law in sorted(laws):
 if law in seen:continue
 uniq.append(law);seen.update(variants(law))
print('قوانين فريدة',len(uniq))
worlds=[]
for a in itertools.product([0,1],repeat=4):
 for b in itertools.product([0,1],repeat=4):worlds.append((2,a,b))
for _ in range(20000):
 worlds.append((4,tuple(random.randrange(4) for _ in range(16)),tuple(random.randrange(4) for _ in range(16))))
# ترجمة التعبير إلى دالة
def compile_expr(e):
 return eval(f"lambda x,y,z,add,mul,n: {e.replace('+','+').replace('*','*')}",{})
# تقييم مباشر بتحويل + و* إلى جداول: نستعمل تحليل بسيط
import re
def ev(e,vals,add,mul,n):
 # e بصيغة (a+b) أو متغير
 if len(e)==1:return vals[e]
 # إيجاد العملية الخارجية
 depth=0
 for i,c in enumerate(e):
  if c=='(':depth+=1
  elif c==')':depth-=1
  elif depth==1 and c in '+*':
   l=ev(e[1:i],vals,add,mul,n);r=ev(e[i+1:-1],vals,add,mul,n)
   return (add if c=='+' else mul)[l*n+r]
 raise ValueError(e)
fingerprints=[]
for l,r in uniq:
 fp=[]
 for n,add,mul in worlds:
  ok=all(ev(l,dict(zip('xyz',v)),add,mul,n)==ev(r,dict(zip('xyz',v)),add,mul,n) for v in itertools.product(range(n),repeat=3))
  fp.append(ok)
 fingerprints.append(fp)
# علاقة A=>B كاذبة إن وجد عالم يصح فيه A ويكسر B
total=len(uniq)*(len(uniq)-1);refuted=0
for i in range(len(uniq)):
 for j in range(len(uniq)):
  if i==j:continue
  if any(fingerprints[i][w] and not fingerprints[j][w] for w in range(len(worlds))):refuted+=1
print('علاقات',total,'حسمت كاذبة',refuted,'بقيت',total-refuted)
