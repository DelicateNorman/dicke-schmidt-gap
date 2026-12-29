"""Interval enclosures using elementary decreasing integral tails."""
from flint import arb, ctx
from verify import require

for prec in (128,256):
    ctx.prec = prec
    m = 10000
    A = 4*(6*arb.pi()).sqrt()
    L = A.log()-1
    H = arb(3)/2+arb.const_euler()-A.log()
    for k in range(2,m+1):
        K = arb(k*(k+1))
        b = (K-1+(K*(K-2)).sqrt())**(-2)
        L += (1-b).log()
        H -= (1-b).log()+b*b.log()/(1-b)
    # b_k <= k^-4. The missing log-product is bounded in magnitude
    # by the integral of 2/x^4. For entropy use (2+8 log x)/x^4.
    err = arb(2)/(3*m**3)
    extra = (2+8*(arb(m).log()+arb(1)/3))/(3*m**3)
    D = (L+arb(0,err)).exp()
    shift = H+arb(0,extra)
    guess = 4*arb(3).sqrt()*D
    alpha = (arb(5).sqrt()-1)/2
    purity = arb.pi()*arb.pi().sqrt()/(2*alpha.sin_pi())
    for q in (D,shift,guess,purity):
        require(q.rad() < arb("1e-9"))
    print(prec, "edge", D.str(14), "entropy shift", shift.str(14))
    print("gap conjecture",guess.str(14),"scaled purity limit",purity.str(14))
