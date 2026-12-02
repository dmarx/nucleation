# scratch/manuscripts/organizational-origins-of-misalignment/analysis/audit_a50_checks.py
# Checks of the sketch's Section 3 propositions, run by the audit of A50 (2026-12-02).
import math, random
import numpy as np
# 3.7 competitive ratio
worst=0
for _ in range(20000):
    a=random.uniform(0,5); d=random.uniform(0.01,5); F=random.uniform(0.01,50)
    k=math.floor(F/d)
    for n in range(1,200):
        pol = n*(a+d) if n<=k else n*a+k*d+F
        opt = n*a+min(n*d,F)
        r=pol/opt; bound=2-a/(a+d)
        if r>bound+1e-9: worst=max(worst,r-bound)
print("3.7 violations of 2-a/c_r:",worst)
# 3.9.2
q=np.linspace(0,1,100001); r=0.7+2.4*q*(1-q)
print("3.9.2 max r",r.max(),"feasible edges",(1-math.sqrt(.5))/2,(1+math.sqrt(.5))/2, q[r<=1].max() if False else q[(r<=1)&(q<.5)].max())
# 3.8 table
for name,c0,cR,F,n in [("A",12,3,20,1),("B",4,2,2,10),("C",12,3,2,10),("D",4,3,20,1)]:
    print(name,"saved",F+n*cR<n*c0,"newly feasible",cR<=5<c0)
# 3.10
print("3.10", (2-4),(9-10),(2-4)+(9-1))
# 3.9.1
print("3.9.1 X years",24/3,"Y years",6/3)
# 3.3.2 pitchfork
mu=0.3; z=math.sqrt(mu); print("3.3.2 deriv",mu-3*z*z,-2*mu)
# 3.3.4
e=0.01; print("3.3.4 eig",np.linalg.eigvals(np.array([[1-e,e],[e,1-e]])))
# 3.5.2 commute time bounds on random graphs
viol=0
for trial in range(300):
    n=random.randint(3,9)
    edges=set()
    perm=list(range(n)); random.shuffle(perm)
    for i in range(1,n): edges.add(tuple(sorted((perm[i],perm[random.randrange(i)]))))
    for _ in range(random.randint(0,n)):
        i,j=random.sample(range(n),2); edges.add(tuple(sorted((i,j))))
    E=len(edges); eps=random.uniform(0.05,0.9)
    U={e:random.uniform(0,4) for e in edges}
    Q=np.zeros((n,n))
    for (i,j),u in U.items(): Q[i,j]=Q[j,i]=eps**u
    L=np.diag(Q.sum(1))-Q
    Lp=np.linalg.pinv(L)
    # minimax barrier via Floyd-Warshall on max
    M=np.full((n,n),np.inf); np.fill_diagonal(M,0)
    for (i,j),u in U.items(): M[i,j]=M[j,i]=u
    for k in range(n):
        M=np.minimum(M,np.maximum(M[:,[k]],M[[k],:]))
    for i in range(n):
        for j in range(i+1,n):
            R=Lp[i,i]+Lp[j,j]-2*Lp[i,j]
            # commute time for CTMC with rates q: compute via hitting times
            kappa=n*R
            lo=n*eps**(-M[i,j])/E; hi=n*(n-1)*eps**(-M[i,j])
            if not (lo*(1-1e-9)<=kappa<=hi*(1+1e-9)): viol+=1
print("3.5.2 bound violations:",viol)
# verify kappa=n*R via hitting times on one chain
n=5; Q=np.random.rand(n,n); Q=(Q+Q.T)/2; np.fill_diagonal(Q,0)
G=Q-np.diag(Q.sum(1))
def hit(G,j):
    idx=[i for i in range(len(G)) if i!=j]
    A=G[np.ix_(idx,idx)]; h=np.linalg.solve(A,-np.ones(len(idx)))
    out=np.zeros(len(G)); out[idx]=h; return out
L=-G; Lp=np.linalg.pinv(L); R=Lp[0,0]+Lp[1,1]-2*Lp[0,1]
print("kappa vs nR", hit(G,1)[0]+hit(G,0)[1], n*R)
# 3.15 gains derivatives numerically
k,w=1.3,0.7; h=1e-6
ge=lambda k: w*w/(k*k+w*w); gn=lambda k: k*k/(k*k+w*w)
print("3.15 dGe",(ge(k+h)-ge(k))/h,-2*k*w*w/(k*k+w*w)**2,"dGn",(gn(k+h)-gn(k))/h)
# Wiener
Sd,Sn,lam=2.,3.,0.5; xs=np.linspace(0,1,100001); j=Sd*(1-xs)**2+lam*Sn*xs**2; print("Wiener",xs[j.argmin()],Sd/(Sd+lam*Sn))
# 3.4 Schur
k1,k2,x1,x3=2.,3.,1.,-0.5; x2=(k1*x1+k2*x3)/(k1+k2); print("3.4",0.5*k1*(x1-x2)**2+0.5*k2*(x2-x3)**2, 0.5*k1*k2/(k1+k2)*(x1-x3)**2)
