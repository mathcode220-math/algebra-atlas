# توليد قوانين عمليتين بعمليتين على الأكثر، وحذف المكرر بالتماثل
import itertools
# تعبير: متغير x/y/z أو عملية +/* على تعبيرين، بمجموع عمليات <=2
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
print('تعبيرات',len(all_e))
laws=set()
for l in all_e:
 for r in all_e:
  if l<r:laws.add((l,r))
print('قوانين قبل حذف التماثل',len(laws))

# حذف المكرر: تبديل العمليتين، وتبديل المتغيرات، وقلب طرفي القانون
def variants(law):
 l,r=law;out=set()
 for perm in itertools.permutations('xyz'):
  m=dict(zip('xyz',perm))
  def tr(s,swap):
   s=''.join(m.get(c,c) for c in s)
   if swap:s=s.translate(str.maketrans('+*','*+'))
   return s
  for swap in [False,True]:
   a,b=tr(l,swap),tr(r,swap)
   out.add(tuple(sorted((a,b))))
 return out
uniq=set()
for law in laws:
 if law not in uniq:
  uniq.update(variants(law))
# عدد الفئات
seen=set();classes=0
for law in laws:
 if law in seen:continue
 classes+=1;seen.update(variants(law))
print('قوانين فريدة بعد حذف التماثل',classes)
