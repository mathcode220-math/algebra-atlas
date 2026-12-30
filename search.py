# بحث ملايين المحاولات: معادلات مرشحة في فضاء متجهي فوق Z2، فحصها على كل المتجهات
import itertools,random
random.seed(5)
# متجهات Z2^3، عمليات: جمع، ضرب عددي بثابت، تركيب عشوائي من تعبيرات
vecs=list(itertools.product([0,1],repeat=3))
def add(x,y):return tuple(a^b for a,b in zip(x,y))
def scale(c,x):return tuple(c&a for a in x)
# تعبيرات من صورة f(v)=A v + B w ... نبحث عن معادلات تصدق دائما بين تعبيرين عشوائيين
def rand_expr():
 # معاملات لثلاثة متغيرات v,w,u
 return tuple(random.randint(0,1) for _ in range(3))
def ev(coef,vals):
 r=(0,0,0)
 for c,v in zip(coef,vals):
  if c:r=add(r,v)
 return r
found=0;trials=2000000
seen=set()
for _ in range(trials):
 e1,e2=rand_expr(),rand_expr()
 if e1==e2:continue
 ok=all(ev(e1,vals)==ev(e2,vals) for vals in itertools.product(vecs,repeat=3))
 if ok:
  key=(e1,e2)
  if key not in seen:seen.add(key);found+=1
print('محاولات',trials,'معادلات صادقة غير بديهية الشكل',found)
