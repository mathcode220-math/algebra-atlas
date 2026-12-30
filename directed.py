# عوالم مبنية ذكية (شبكات وحلقات وعمليات منظمة) لحسم علاقات القوانين الباقية
# يقارن: المكتبة الصغيرة الأصلية وحدها، ثم مع العوالم المبنية
import itertools, random, math
import numpy as np

random.seed(2)

def exprs(ops):
    if ops == 0:
        yield from ['x', 'y', 'z']; return
    for a in range(ops):
        for op in ['+', '*']:
            for l in exprs(a):
                for r in exprs(ops - 1 - a):
                    yield f'({l}{op}{r})'

all_e = set()
for o in range(3):
    all_e.update(exprs(o))
laws = set((l, r) for l in all_e for r in all_e if l < r)

def variants(law):
    l, r = law; out = set()
    for perm in itertools.permutations('xyz'):
        m = dict(zip('xyz', perm))
        def tr(s, swap):
            s = ''.join(m.get(c, c) for c in s)
            return s.translate(str.maketrans('+*', '*+')) if swap else s
        for swap in [False, True]:
            out.add(tuple(sorted((tr(l, swap), tr(r, swap)))))
    return out

uniq = []; seen = set()
for law in sorted(laws):
    if law in seen: continue
    uniq.append(law); seen.update(variants(law))
print('قوانين فريدة', len(uniq))

# --- المكتبة الأصلية: كل عوالم عنصرين + 2000 عالم عشوائي بثلاثة عناصر (بذرة 2) ---
base = []
for a in itertools.product([0, 1], repeat=4):
    for b in itertools.product([0, 1], repeat=4):
        base.append((2, a, b))
for _ in range(2000):
    base.append((3, tuple(random.randrange(3) for _ in range(9)),
                    tuple(random.randrange(3) for _ in range(9))))

# --- عوالم مبنية: كل عالم (n, جدول+, جدول*) ---
def table(n, f):
    return tuple(f(a, b) % n for a in range(n) for b in range(n))

smart = []
def add_world(n, f, g):
    smart.append((n, table(n, f), table(n, g)))
    smart.append((n, table(n, g), table(n, f)))  # بالتبديل أيضاً

for n in range(2, 9):
    add_world(n, lambda a, b: a + b, lambda a, b: a * b)          # حلقة Z_n
    add_world(n, lambda a, b: min(a, b), lambda a, b: max(a, b))  # شبكة سلسلة
    add_world(n, lambda a, b, n=n: min(a + b, n - 1), lambda a, b: min(a, b))  # استوائي
    add_world(n, lambda a, b, n=n: min(a + b, n - 1), lambda a, b: max(a, b))
    add_world(n, lambda a, b: a + b, lambda a, b: min(a, b))
    add_world(n, lambda a, b: a * b, lambda a, b: max(a, b))
    add_world(n, lambda a, b: a - b, lambda a, b: a * b)
for n in (4, 8):  # عمليات بتّية وشبكة بولية (اتحاد/تقاطع)
    add_world(n, lambda a, b: a ^ b, lambda a, b: a & b)
    add_world(n, lambda a, b: a | b, lambda a, b: a & b)
    add_world(n, lambda a, b: a | b, lambda a, b: a ^ b)
for n in (3, 4, 5, 6):  # أزواج من عمليات بسيطة منظمة
    ops = [lambda a, b: a, lambda a, b: b, lambda a, b: 0,
           lambda a, b, n=n: n - 1, lambda a, b: min(a, b),
           lambda a, b: max(a, b), lambda a, b: a + b,
           lambda a, b: a * b, lambda a, b: a - b,
           lambda a, b: b - a]
    for f in ops:
        for g in ops:
            smart.append((n, table(n, f), table(n, g)))
# عوالم خطية منظمة: a op b = p*a + q*b + r (mod n)
for n, with_r in ((3, True), (4, True), (5, True), (6, False), (7, False)):
    lin = []
    for p in range(n):
        for q in range(n):
            for r in (range(n) if with_r else [0]):
                lin.append(table(n, lambda a, b, p=p, q=q, r=r: p * a + q * b + r))
    for t1 in lin:
        for t2 in lin:
            smart.append((n, t1, t2))

# إزالة المكرر داخل المبنية، وما يطابق عالماً أصلياً
base_set = set(base)
smart = [w for w in dict.fromkeys(smart) if w not in base_set]
print('عوالم أصلية', len(base), 'عوالم مبنية جديدة', len(smart))

# --- تقييم القوانين على مجموعة عوالم، مجمّعة بحسب n ---
expr_list = sorted(all_e)
expr_idx = {e: i for i, e in enumerate(expr_list)}

def parse(e):
    if len(e) == 1: return e
    depth = 0
    for i, c in enumerate(e):
        if c == '(': depth += 1
        elif c == ')': depth -= 1
        elif depth == 1 and c in '+*':
            return (c, parse(e[1:i]), parse(e[i + 1:-1]))
    raise ValueError(e)

trees = [parse(e) for e in expr_list]

def holds_matrix(worlds):
    """H[i, w] = القانون i يصح في العالم w"""
    H = np.zeros((len(uniq), len(worlds)), dtype=bool)
    by_n = {}
    for wi, w in enumerate(worlds):
        by_n.setdefault(w[0], []).append(wi)
    for n, idxs in by_n.items():
        idxs = np.array(idxs)
        add = np.array([worlds[i][1] for i in idxs], dtype=np.int64).reshape(-1, n, n)
        mul = np.array([worlds[i][2] for i in idxs], dtype=np.int64).reshape(-1, n, n)
        assigns = np.array(list(itertools.product(range(n), repeat=3)), dtype=np.int64)
        W = len(idxs); rows = np.arange(W)[:, None]
        vals = [None] * len(expr_list)
        def ev(t):
            if t == 'x': return np.broadcast_to(assigns[:, 0], (W, len(assigns)))
            if t == 'y': return np.broadcast_to(assigns[:, 1], (W, len(assigns)))
            if t == 'z': return np.broadcast_to(assigns[:, 2], (W, len(assigns)))
            op, l, r = t
            tab = add if op == '+' else mul
            return tab[rows, ev(l), ev(r)]
        for ei, t in enumerate(trees):
            vals[ei] = ev(t)
        for li, (l, r) in enumerate(uniq):
            H[li, idxs] = (vals[expr_idx[l]] == vals[expr_idx[r]]).all(axis=1)
    return H

def remaining(H):
    """علاقات A=>B لم يحسمها أي عالم (لا عالم يصح فيه A ويكسر B)"""
    packed = np.packbits(H, axis=1)
    # نكمل إلى مضاعفات 8 بايتات ثم نحوّل إلى uint64
    pad = (-packed.shape[1]) % 8
    if pad: packed = np.pad(packed, ((0, 0), (0, pad)))
    bits = packed.view(np.uint64)
    total = len(uniq) * (len(uniq) - 1)
    refuted = 0
    for i in range(len(uniq)):
        refuted += int(((bits[i] & ~bits) != 0).any(axis=1).sum())  # i نفسه لا يُحسب
    return total, refuted, total - refuted

Hb = holds_matrix(base)
print('الأصلية وحدها: علاقات/حسمت/بقيت =', remaining(Hb))
Hs = holds_matrix(smart)
print('المبنية وحدها: علاقات/حسمت/بقيت =', remaining(Hs))
H = np.hstack([Hb, Hs])
print('معاً: علاقات/حسمت/بقيت =', remaining(H))
# كم قانوناً يصح في كل العوالم (مرشح قانوناً عاماً في هذه الشريحة)؟
print('قوانين تصح في كل العوالم معاً:', int(H.all(axis=1).sum()))
print('قوانين لا تصح في أي عالم:', int((~H.any(axis=1)).sum()))

# أصناف التكافؤ بالبصمات: قوانين لا تميزها العوالم
print('انتهى التقييم، الباقي يحتاج برهنة آلية أو عوالم مصممة لكل قانون')
