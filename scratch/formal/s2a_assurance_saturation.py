"""Check of A5 §§3-4 models (exchange "Explain Questions Answer Game", 2026-11-28).
Filed with CLAIM-tmpkkn1e. Run: python3 -I scratch/formal/s2a_assurance_saturation.py"""
# A5 sec 3 widget: d(e)=1-exp(-0.75 e), e=B/lambda
import math
def m(lam,B,q):
    e=B/lam; d=1-math.exp(-.75*e); good=lam*q; bad=lam*(1-q); leak=bad*(1-d)
    return e,d,leak,leak/(good+leak)
for lam,B,q in [(100,400,.8),(200,400,.8),(200,400,.6),(400,400,.8)]:
    e,d,L,f=m(lam,B,q); print(lam,B,q,"e=%.2f d=%.4f leaked=%.3f frac=%.4f"%(e,d,L,f))
# additive vs multiplicative: separate effects of doubling volume (holding e) vs halving e
base=m(100,400,.8)[2]
print("volume x2, effort held:",m(200,800,.8)[2]/base, " effort halved, volume held:", m(100,200,.8)[2]/base, " both:", m(200,400,.8)[2]/base)
# A5 sec4 chart
c=8+2+1; dsp=2+6+5; ret=4+1.5+.5
print("dev effort fall",1-2/8,"total change",dsp/c-1,"retained",ret/c-1)
