from itertools import permutations
from fractions import Fraction
from math import prod, factorial
counts = {1:1,2:15,3:20,5:24}
def prob(k):
    return Fraction(sum(c for i,c in counts.items() if k%i==0),60)
def cycles(a):
    unseen=set(range(len(a)))
    while unseen:
        i=unseen.pop()
        j=a[i]
        n=1
        while j!=i:
            unseen.remove(j)
            n+=1
            j=a[j]
        yield n
for n in range(2,9):
    for k in (15,30):
        total=0
        for a in permutations(range(n)):
            lengths=list(cycles(a))
            p=prod(prob(k//d) if k%d==0 else 0 for d in lengths)
            total+=p
            bad=n-lengths.count(1) if k==30 else n
            assert p**k<=Fraction(3,4)**bad
        avg=total/factorial(n)
        if k==30:
            assert max(0,(n*avg-1)/(n-1))**30<=Fraction(3,4)**n
        else:
            assert avg**k<=Fraction(3,4)**n
        print(n,k,avg)
