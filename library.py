# مكتبة عوالم صغيرة مميزة وتقييم القوانين عليها
import itertools,random
random.seed(2)
# عوالم عنصرين كلها 256، وعينة عوالم ثلاثة عناصر
worlds=[]
for a in itertools.product([0,1],repeat=4):
 for b in itertools.product([0,1],repeat=4):
  worlds.append((2,a,b))
for _ in range(2000):
 a=tuple(random.randrange(3) for _ in range(9))
 b=tuple(random.randrange(3) for _ in range(9))
 worlds.append((3,a,b))
print('عوالم المكتبة',len(worlds))
# قانونا مثال: التوزيع والامتصاص، كم عالم يحققهما
def check(world,law):
 n,add,mul=world
 for vals in itertools.product(range(n),repeat=3):
  x,y,z=vals
  if law=='dist':
   if mul[x*n+add[y*n+z]]!=add[mul[x*n+y]*n+mul[x*n+z]]:return False
  if law=='absorb':
   if add[x*n+mul[x*n+y]]!=x:return False
 return True
for law in ['dist','absorb']:
 print(law,sum(check(w,law) for w in worlds))
