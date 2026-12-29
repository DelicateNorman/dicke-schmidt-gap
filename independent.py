"""Forward probabilities on the full color grid, plus exact spectral checks."""
from fractions import Fraction as F
from math import factorial
import sympy as sy
from verify import trace, require


def words(N, p):
    n = N // 2
    M = N * p
    L = 2 * p
    w = {(0,) * L: F(1)}
    for j in range(M):
        v = {}
        for a, val in w.items():
            delta = [L*i - j for i in a]
            dist = sum((x+y)**2 for x, y in zip(delta, delta[1:] + delta[:1]))
            q = F(p*dist, 2*L**2*(M-j)*(j+p))
            require(0 <= q < 1)
            for i, c in enumerate(a):
                if c < n:
                    b = a[:i]+(c+1,)+a[i+1:]
                    v[b] = v.get(b, 0) + val*F(n-c, M-j)/(1-q)
        w = v
    return w[(n,)*L]*F(factorial(N)**p*p**M*factorial(p-1),factorial(M+p-1))


for N, limit in [(2,6),(4,4)]:
    for p in range(1,limit+1):
        require(words(N,p) == trace(N,p))
print("10 independent forward moment checks passed")

for M in range(2,19):
    d = sy.diag(*(i*(M-i) for i in range(1,M)))
    lap = sy.Matrix(M-1,M-1,lambda i,j: 2 if i==j else -int(abs(i-j)==1))
    require((lap*d).eigenvals() == {k*(k+1):1 for k in range(1,M)})
print("17 exact bridge spectra passed")

for p in range(2,9):
    L = 2*p
    shift = sy.eye(L)[:,list(range(1,L))+[0]]
    J = sy.eye(L)-sy.ones(L)/L
    C = J*(sy.eye(L)+shift).T*(sy.eye(L)+shift)*J/2
    for k in range(1,7):
        K = k*(k+1)
        d = (sy.eye(L)-C/K).det()
        if k==1:
            rhs = F(4**(p-1),p)
        else:
            r = K-1-sy.sqrt(K*(K-2))
            rhs = (1+r)**(L-1)*(1-r)/(1-r**L)
        require(sy.simplify(sy.expand(d*rhs**2-1)) == 0)
print("42 color determinants passed")
