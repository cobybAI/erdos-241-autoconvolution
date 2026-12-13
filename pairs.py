"""Two-coordinate truncated moments. EXPLORATORY, no proof from these grids.
NumPy only. Deterministic active-set search with column and row scaling.
"""
import itertools
import numpy as np

# Ordered indices of (degree, number of x in each of two monomials).
# Exchange of coordinates, conjugation, and common phase reduce all entries.
indices=[(r,i,j) for r in range(4) for i in range(r+1) for j in range(i+1) if i+j<=r]

def features(x,y,angle):
    M=[]
    for r,i,j in indices:
        l=i+j
        M.append(.5*(x**l*y**(2*r-l)+y**l*x**(2*r-l))*np.cos((i-j)*angle))
    return np.stack(M)
def target(s,n=8192):
    # Chebyshev-weighted arcsine model. Quadrature of the common central arc
    # by Plancherel for the convolution of three (modulated) measures.
    a=np.arccos(np.linspace(1,-1,n+1))
    c=a-.01365*np.sin(2*a)/2-.00023*np.sin(4*a)/4
    p=np.diff(c)/np.pi
    x=(np.arange(n)+.5)/n-.5
    b=.57463960715152
    f=np.fft.fft(p,4*n)
    g=np.fft.fft(p*np.exp(2j*np.pi*s*x),4*n)
    h=[f**i*g**(3-i) for i in range(4)]
    rho=g[0].real
    values=[]
    for r,i,j in indices:
        gaussian=sum(rho**sum((k<i)!=(perm[k]<j) for k in range(r))
                     for perm in itertools.permutations(range(r)))
        sub=2/b*np.vdot(h[j],h[i]).real/4 if r==3 else 0
        values.append(gaussian-sub)
    return np.array(values)
def nnls(M,v):
    # Minimize Euclidean residual, with an active set of nonnegative weights.
    scale=np.linalg.norm(M,axis=1)
    M=M/scale[:,None]
    v=v/scale
    c=np.linalg.norm(M,axis=0)
    A=M/c
    J=[]
    w=np.zeros(A.shape[1])
    for it in range(500):
        residual=v-A@w
        grad=residual@A
        grad[J]=0
        j=int(grad.argmax())
        if grad[j]<1e-15: break
        J.append(j)
        for inner in range(60):
            z=np.linalg.lstsq(A[:,J],v,rcond=1e-12)[0]
            if np.min(z)>0:
                w[J]=z
                break
            jj=np.where(z<=0)[0]
            old=w[J]
            t=min(old[i]/(old[i]-z[i]) if old[i]>0 else 0 for i in jj)
            w[J]=old+t*(z-old)
            drop=[i for i in J if w[i]<1e-14]
            for i in drop:
                w[i]=0
                J.remove(i)
    return w/c
if __name__=="__main__":
    # Real radii up to 2 and angles in [0,pi]. Randomize the common phase
    # and average over both permutations and conjugations of each point.
    radii=np.linspace(0,2,33)
    x,y,a=np.meshgrid(radii,radii,np.linspace(0,np.pi,49),indexing="ij")
    I=x<=y
    M=features(x[I],y[I],a[I])
    print("Independent coordinates:",indices)
    print("shift, max unscaled residual, nonzero atoms, min positive mass, grid drift")
    for s in [1/32,1/16,1/8,1/4,.375,.5,.625,.75,1,1.25,1.5,2,3,5,8]:
        v=target(s)
        w=nnls(M,v)
        print("%7.5f %.6g %d %.4g %.4g"%(s,np.max(abs(M@w-v)),sum(w>0),
              w[w>0].min(),np.max(abs(v-target(s,2**14)))))
