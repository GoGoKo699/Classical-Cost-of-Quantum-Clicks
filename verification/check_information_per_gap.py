from math import log,cos,exp,pi,sqrt
def series(a):
    b=sqrt(max(0,1-a*a))
    return 1-b+log((1+b)/2)
for a in [.1,.6,.99,1.]:
    z=[1+a*cos(2*pi*(i+.5)/8192) for i in range(8192)]
    assert abs(sum(x*log(x) for x in z)/len(z)-series(a))<2e-9
def integrate(n):return sum(series(exp(-(i+.5)*12/n)) for i in range(n))*24/n
j=integrate(24000)
assert .27169<j<.27170 and abs(j-integrate(12000))<1e-6
print("Angular averages and cutoff integral OK",j)
