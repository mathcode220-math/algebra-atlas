# عوالم صغيرة مضادة: عوالم بعنصرين وعمليتين، أي القوانين تحقق وأيها تكسر
import itertools,random
random.seed(1)
# عالم: جدولا + و* على {0,1}
def worlds():
 for a in itertools.product([0,1],repeat=4):
  for b in itertools.product([0,1],repeat=4):
   yield a,b
print('عوالم عنصرين',2**8)
# تقييم تعبيرات بسيطة: قوانين التوزيع والتبديل والتجميع أمثلة
def ev(expr,add,mul,vals):
 # expr شجرة: ('x',) أو ('+',l,r)
 if len(expr)==1:return vals[expr[0]]
 op,l,r=expr;t=add if op=='+' else mul
 return t[ev(l,add,mul,vals)*2+ev(r,add,mul,vals)]
X,Y,Z=('x',),('y',),('z',)
laws={
 'تبديل الجمع':(('+',X,Y),('+',Y,X)),
 'تبديل الضرب':(('*',X,Y),('*',Y,X)),
 'توزيع':(('*',X,('+',Y,Z)),('+',('*',X,Y),('*',X,Z))),
 'امتصاص':(('+',X,('*',X,Y)),X),
}
vals_list=[dict(zip('xyz',v)) for v in itertools.product([0,1],repeat=3)]
counts={k:0 for k in laws}
for add,mul in worlds():
 for name,(l,r) in laws.items():
  if all(ev(l,add,mul,v)==ev(r,add,mul,v) for v in vals_list):counts[name]+=1
print(counts)
