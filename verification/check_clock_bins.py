"""Integrate the exact qubit waiting law over clock bins via cubic poles."""
import numpy as np
from math import pi,sin,cos
eta=.5
B=3000.
omega2=B**2+1
den=np.array([1,1+2*eta,2*eta+omega2,eta*omega2])
roots=np.roots(den)
res=eta*np.polyval([2,2,omega2],roots)/np.polyval(np.polyder(den),roots)
assert abs(sum(-res/roots)-1)<1e-10
for c,period in [(pi,2),(2*pi/3,3),(pi/2,4),(pi*2**.5,0)]:
    h=c/B
    left=h*np.arange(int(60/h))
    p=sum(w*np.exp(r*left)*np.expm1(r*h)/r for w,r in zip(res,roots)).real
    q=-np.exp(-eta*left)*np.expm1(-eta*h)
    assert min(p)>-1e-12 and abs(p.sum()-1)<1e-10
    tv=np.abs(p-q).sum()/2
    avg=sum(abs(cos((j+.5)*c)) for j in range(period))/period if period else 2/pi
    predicted=eta*abs(sin(c/2)/(c/2))*avg/(1+eta)
    assert abs(tv-predicted)<.001
    print('bin phase',round(c,6),'distance',round(tv,8),'limit',round(predicted,8))
