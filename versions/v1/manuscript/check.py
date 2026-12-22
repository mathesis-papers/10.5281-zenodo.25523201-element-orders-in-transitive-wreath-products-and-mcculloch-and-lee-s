"""Run with Python 3.9 or later to check the A5 counts and ranks 1 through 6."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import lcm

identity = tuple(range(5))
def compose(a, b):
    return tuple(a[i] for i in b)

def order(a):
    b = identity
    for k in range(1, 61):
        b = compose(a, b)
        if b == identity:
            return k
    raise ValueError(a)

A = [a for a in permutations(identity)
     if sum(x > y for i, x in enumerate(a) for y in a[i+1:]) % 2 == 0]
counts = Counter(map(order, A))
assert counts == {1: 1, 2: 15, 3: 20, 5: 24}
pairs = Counter()
for a in A:
    for b in A:
        x, y = compose(a, b), compose(b, a)
        assert order(x) == order(y)
        pairs[x] += 1
assert pairs == Counter({a: 60 for a in A})
print("A5 order counts", sorted(counts.items()))
print("All 3600 ordered pairs give 60 products with 60 preimages each.")
for n in range(1, 7):
    q = 2**(n-1)
    distribution = Counter({1: 1})
    for _ in range(q):
        nxt = Counter()
        for k, v in distribution.items():
            for o, c in counts.items():
                nxt[lcm(k, o)] += v*c
        distribution = nxt
    assert sum(distribution.values()) == 60**q
    assert distribution[30] == (60**q - 45**q - 40**q - 36**q
                                + 25**q + 21**q + 16**q - 1)
    r = Fraction((2**n - 1)*distribution[30], 2**n * 60**q)
    assert (r > Fraction(1, 2)) == (n >= 4)
    print("rank", n, "proportion", r)
