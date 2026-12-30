# أشباه الجبر الخطي: فضاء فوق شبه حلقة بولية، بحث ملايين المحاولات عن معادلات صادقة
import itertools,random
random.seed(9)
vecs=list(itertools.product([0,1],repeat=3))
def add(x,y):return tuple(a|b for a,b in zip(x,y))  # جمع بلا عكس: OR
def ev(coef,vals):
 r=(0,0,0)
 for c,v in zip(coef,vals):
  if c:r=add(r,v)
 return r
found=[]
for _ in range(1000000):
 e1=tuple(random.randint(0,1) for _ in range(3))
 e2=tuple(random.randint(0,1) for _ in range(3))
 if e1==e2:continue
 if all(ev(e1,vals)==ev(e2,vals) for vals in itertools.product(vecs,repeat=3)):
  found.append((e1,e2))
print('محاولات مليون، معادلات صادقة',len(found))
for f in found[:5]:print(f)
