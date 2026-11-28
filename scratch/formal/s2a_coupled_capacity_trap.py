"""Check of A3 §6 toy model (exchange "Explain Questions Answer Game", 2026-11-28).
Filed with CLAIM-tmpc0gv3. Run: python3 -I scratch/formal/s2a_coupled_capacity_trap.py"""
# A3 sec 6 toy model, as coded in the widget
import numpy as np
def run(p,c,e,n=60):
    for _ in range(n):
        np_=(1-.16)*p+.16*(e+(1-e)*c*c); nc=(1-.13)*c+.13*(e+(1-e)*p*p); p,c=np_,nc
    return p,c
print("e=0, n=60:")
for p0 in [0.05,0.3,0.65,0.9,0.99,1.0]: print(" p0",p0, ["%.4f"%x for x in run(p0,.6,0)])
print("e=0, n=2000:")
for p0 in [0.65,0.99,1.0]: print(" p0",p0, ["%.6f"%x for x in run(p0,.6,0,2000)])
print("start (0.999,1.0) n=2000:", run(0.999,1.0,0,2000))
# Jacobian at (1,1) with e=0
J=np.array([[.84,.32],[.26,.87]]); print("eig at (1,1):",np.linalg.eigvals(J))
# fixed points for e>0, scan grid of starts; count distinct limits
for e in [0.05,0.1,0.2,0.3,0.5,0.7]:
    lims=set()
    for p0 in np.linspace(0.01,1,25):
        for c0 in np.linspace(0.01,1,25):
            p,c=run(p0,c0,e,5000); lims.add((round(p,4),round(c,4)))
    print("e",e,"limits",sorted(lims))
# widget default: initial 0.65, c=0.6, e=0 -> final at 60
print("default widget final:",run(0.65,0.6,0))
# variant: reinforcement gain k=2, capped at 1, e=0 -> threshold at 1/2
def runk(p,c,k,n=3000):
    for _ in range(n):
        np_=(1-.16)*p+.16*min(1,k*c*c); nc=(1-.13)*c+.13*min(1,k*p*p); p,c=np_,nc
    return p,c
for s in [0.45,0.49,0.51,0.55,0.65]: print("k=2 start",s, ["%.4f"%x for x in runk(s,s,2)])
# analytic fixed points check e/(1-e)
for e in [0.05,0.1,0.2,0.3]: print(e, e/(1-e))
