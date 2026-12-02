# scratch/manuscripts/organizational-origins-of-misalignment/analysis/audit_a46_a48_checks.py
# Checks of the sketch's Sections 1-2 numbers, run by the audit of A46-A48 (2026-12-02).
import math, itertools
ok=[]
# 1.2 fidelity construction: y=fx, R=ry, H=hy; dR/df=rx, dH/df=hx
r,h,x=2.0,0.5,0.7
dR=(r*(0.6+1e-6)*x - r*0.6*x)/1e-6; dH=(h*(0.6+1e-6)*x-h*0.6*x)/1e-6
ok.append(('1.2 derivatives', abs(dR-r*x)<1e-6 and abs(dH-h*x)<1e-6))
# negative control: burden independent of y -> dH/df = 0
ok.append(('1.2 control h=0', 0*x==0))
# Hopf: r' = mu r - r^3 ; fixed point sqrt(mu), stable (derivative mu-3r^2 = -2mu <0)
mu=0.3; rs=math.sqrt(mu); ok.append(('Hopf r*', abs(mu*rs-rs**3)<1e-12 and (mu-3*rs**2)<0))
# Prop 2.3
B=12; S1=(10,10); S2=(2,10)
sep=lambda S:(S[0]<=B, S[1]<=B); joint=lambda S:S[0]+S[1]<=B
ok.append(('Prop2.3', sep(S1)==sep(S2)==(True,True) and not joint(S1) and joint(S2)))
# Prop 2.5 sequential vs parallel
ok.append(('Prop2.5', 6+6>10 and max(6,6)<=10))
# Prop 2.6
routes=[(2,9),(6,3)]; lc=min(a for a,b in routes)+min(b for a,b in routes); jc=min(a+b for a,b in routes)
ok.append(('Prop2.6', lc==5 and jc==9))
# 2.7.2 V=1/2 by grid
V=min(max(1-x1,1-(1-x1)) for x1 in [i/1000 for i in range(1001)])
ok.append(('2.7.2 V', abs(V-0.5)<1e-9))
# 2.7.3 cap 1/2: worst distribution over losses L, with rho<=1/2 => average of top two
# 2.9.4
ok.append(('2.9.4', max(3,1+3)==4 and 3+3==6))
ok.append(('2.9.5', 2+1+1==4))
ok.append(('2.10.1', [10-t for t in (2,6,9)]==[8,4,1] and [10-t>=5 for t in (2,6,9)]==[True,False,False]))
ok.append(('2.12.1', 6+4>8 and 2+4<=8 and 6+3>8 and 4+4<=8))
# CLAIM-1008 widget: p=1-e^-k, t=k, F=Phi((h-3)/0.7)
Phi=lambda z:0.5*(1+math.erf(z/math.sqrt(2)))
phi=lambda z:math.exp(-z*z/2)/math.sqrt(2*math.pi)
def best(H):
    ks=[i*H/200000 for i in range(200001)]
    P=lambda k:(1-math.exp(-k))*Phi((H-k-3)/0.7)
    k=max(ks,key=P); return k,P(k)
for H in (6,7):
    k,P=best(H)
    lhs=math.exp(-k)/(1-math.exp(-k)); rhs=phi((H-k-3)/0.7)/0.7/Phi((H-k-3)/0.7)
    print('H',H,'k*',round(k,3),'P',round(P,4),'lhs',round(lhs,4),'rhs',round(rhs,4))
ok.append(('1008 H=6 k*~1.900', abs(best(6)[0]-1.9)<0.01))
for n,v in ok: print(n, 'OK' if v else 'FAIL')
