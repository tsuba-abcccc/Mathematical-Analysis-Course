from math import *
sec=lambda x:1/cos(x); csc=lambda x:1/sin(x); cot=lambda x:1/tan(x); cb=lambda x:copysign(abs(x)**(1/3),x)
a=1.7
T=[
('3.1-3(4)',lambda x:(sqrt(x)+1)*(x-sqrt(x)+1),lambda x:.4*x**2.5+x,[1,2]),
('3.1-3(12)',lambda x:exp(x)*(a**x-exp(-x)/sqrt(1-x*x)),lambda x:(a*e)**x/(1+log(a))-asin(x),[.3,-.5]),
('3.1-3(12)b',lambda x:exp(x)*((1/e)**x-exp(-x)/sqrt(1-x*x)),lambda x:x-asin(x),[.3]),
('3.1-3(20)',lambda x:asin(x)+acos(x),lambda x:pi/2*x,[.3]),
('3.2-1(24)',lambda x:x**5*cb(2-5*x**3)**2,lambda x:-2/125*cb(2-5*x**3)**5+1/200*cb(2-5*x**3)**8,[.5,1,-1]),
('3.2-2(6)',lambda x:x*tan(x)**2,lambda x:x*tan(x)+log(abs(cos(x)))-x*x/2,[.5,2]),
('3.2-2(14)',lambda x:sin(x)*log(tan(x)),lambda x:-cos(x)*log(tan(x))+log(abs(csc(x)-cot(x))),[.5,1.2]),
('3.2-3(6)',lambda x:x**3*cb(1-x),lambda x:-3*(cb(1-x)**4/4-3*cb(1-x)**7/7+3*cb(1-x)**10/10-cb(1-x)**13/13),[.3,2,-1]),
('3.2-3(9)',lambda x:1/sqrt(2*x*x-x+2),lambda x:log(x-.25+sqrt(x*x-x/2+1))/sqrt(2),[1,-2]),
('3.2-3(11)',lambda x:abs(1+x)-abs(1-x),lambda x:(-2*x-1) if x<-1 else (x*x if x<=1 else 2*x-1),[-2,0.3,2]),
('3.3-1(6)',lambda x:(3*x+4)/(x*x+1)**2,lambda x:(4*x-3)/2/(x*x+1)+2*atan(x),[1,-2]),
('3.3-2(1)',lambda x:cos(x)**4*sin(x)**3,lambda x:cos(x)**7/7-cos(x)**5/5,[1]),
('3.3-2(6)',lambda x:cos(4*x)*cos(7*x),lambda x:sin(11*x)/22+sin(3*x)/6,[1]),
('3.3-2(7)',lambda x:1/(4-5*sin(x)),lambda x:log(abs((tan(x/2)-2)/(2*tan(x/2)-1)))/3,[.2,2,-1]),
('3.3-2(10)',lambda x:1/(8-4*sin(x)+7*cos(x)),lambda x:log(abs((tan(x/2)-5)/(tan(x/2)-3))),[.5,-1,2.6]),
('3.3-3(2)',lambda x:(2+x)/cb(3-x),lambda x:-7.5*cb(3-x)**2+.6*cb(3-x)**5,[1,5]),
('3.3-3(6)',lambda x:(x+3)/sqrt(4*x*x+4*x+3),lambda x:sqrt(4*x*x+4*x+3)/4+1.25*log(2*x+1+sqrt(4*x*x+4*x+3)),[1,-2]),
('3.3-3(9)',lambda x:1/(x-sqrt(x*x-1)),lambda x:x*x/2+x/2*sqrt(x*x-1)-.5*log(abs(x+sqrt(x*x-1))),[2,-2]),
('3.3-4(7)',lambda x:(2-sin(x))/(2+cos(x)),lambda x:4/sqrt(3)*atan(tan(x/2)/sqrt(3))+log(2+cos(x)),[1,-2]),
]
bad=0
for n,f,F,P in T:
    for x in P:
        h=1e-6; d=(F(x+h)-F(x-h))/2/h
        if abs(d-f(x))>1e-5*max(1,abs(f(x))): bad+=1; print('BAD',n,x,d,f(x))
print(len(T),'bad',bad)
