"""Exploratory NumPy search only. Values do not certify theorems.
Run python explore.py. No network or input files.
"""
import numpy as np
np.set_printoptions(precision=6, suppress=True, linewidth=140)
def evalcrit(c,der=False):
    n=len(c)
    nfft=4*n
    z=np.fft.fft(c,nfft)
    g=np.fft.ifft(z*(abs(z)**2-2))[:n]
    if not der:return g
    basis=np.eye(n)
    X=np.fft.fft(np.vstack([basis,1j*basis]),nfft)
    D=np.fft.ifft((2*abs(z)**2-2)*X+z*z*X.conj())[:,:n]
    return g,np.hstack([D.real,D.imag])
def solve(n,seed,steps=60):
    rng=np.random.default_rng(seed)
    c=(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(2*n)
    for k in range(steps):
        g,A=evalcrit(c,True)
        t=np.linalg.norm(g)
        if t<1e-11:break
        v=np.linalg.lstsq(A,np.r_[g.real,g.imag],rcond=1e-8)[0]
        d=v[:n]+1j*v[n:]
        c-=d*min(1,.25/np.linalg.norm(d))
    if t<1e-9 and abs(c[0]*c[-1])>1e-7:
        return c
def op(c):
 n=len(c)
 a=np.subtract.outer(np.arange(n),np.arange(n))
 L=np.where(a>=0,c[a],0)
 R=np.where(a>=0,c[::-1].conj()[a],0)
 K=L@L.T.conj()-R@R.T.conj()
 T=np.convolve(c,c[::-1].conj())[a+n-1]
 return T,K

def profile(n):
    # Smooth corrections to the arcsine measure. Minimize discrete Fourier energy
    # in eight even Chebyshev directions by a Newton iteration.
    s=np.arange(8*n)
    x=(s-4*n)/n
    def ft(f):return np.fft.rfft(np.roll(f,-4*n)).real
    def inv(F):return np.roll(np.fft.irfft(F),4*n)
    def mass(a):
        t=np.arccos(np.clip(2*x-1/n,-1,1))
        c=t.copy()
        for i,b in enumerate(a,1):c+=b*np.sin(2*i*t)/(2*i)
        return -np.diff(c,append=0)/np.pi
    a=np.zeros(8)
    M=np.array([ft(mass(ai)-mass(a)) for ai in np.eye(len(a))])
    for i in range(7):
        F=ft(mass(a))
        a-=np.linalg.solve((M*F**2)@M.T,M@F**3)/3
    p=mass(a)
    assert p.min()>=-1e-12
    F=ft(p)
    q,r,h,k=[inv(F**i)*n for i in (2,3,4,6)]
    b=h[4*n]
    mu3=6-2*k[4*n]/b
    D=abs(x)@q/n
    print("grid, discrete energy, sixth, mean difference",n,b,mu3,D)
    # Toeplitz quadrature of q(x-y). Approximate cell averages on the
    # diagonal, which is sensitive to the integrable logarithmic singularity.
    for m in [128,256,512]:
        idx=np.abs(np.subtract.outer(np.arange(m),np.arange(m)))
        l=n//m
        qq=q[4*n+np.arange(m)*l].copy()
        qq[0]=(q[4*n]+2*q[4*n+1:4*n+l]@(1-np.arange(1,l)/l))/l
        R=qq[idx]/m
        L=np.sum((R@R)*R)
        A=2-2*D-2*L/b
        print("m, trace cube, lower p, upper p",m,L,D/4,(1-D*D/A)/2)
    for j in range(3,9):
        d=2.**(-j)
        z=r[4*n+n//2+1:4*n+n//2+1+n//2**j]
        print("width, scaled exterior mass",d,2*np.sum(z*(1-z/b))/n/d**1.5)

def search():
    # A real-axis split Jacobian for P[(|X|^2-2)X]=0 on n frequencies.
    for n in (4,7,12,20):
        rows=[]
        for seed in range(72):
            c=solve(n,seed)
            if c is None:continue
            T,K=op(c)
            a=np.linalg.eigvalsh(T)[-1]
            err=np.linalg.norm((T-2*np.eye(n))@K)
            rows.append((a,err,seed,max(abs(np.fft.fft(c,1024)))))
        if rows:
            print("modes, converged, max eigenvalue, max TK error, best seed, sampled norm",
                  n,len(rows),max(rows)[0],max(row[1] for row in rows),*max(rows)[2:])
    # Isolate one symmetric critical point in four modes.
    for t in np.roots([1,3,-3,-3]):
        c=np.array([1,t,t,1])*np.sqrt(2/(6+3*t+3*t*t))
        print("t, coefficients, T spectrum",t,c,np.linalg.eigvalsh(op(c)[0]))
    # Positive and negative isolated branches are not an exhaustive search.

def mat(n,off,kind,ret=False):
 a=np.arccos(np.linspace(1,-1,n+1))
 p=np.diff(a-.0136*np.sin(2*a)/2-.00023*np.sin(4*a)/4)/np.pi
 s,t=np.where((np.add.outer(np.arange(n),np.arange(n))>=off)&(np.add.outer(np.arange(n),np.arange(n))<n+off))
 d=len(s)
 w=np.sqrt(p[s]*p[t])
 L=np.zeros((2*n,d))
 L[s,np.arange(d)]=np.sqrt(p[t])
 L[t+n,np.arange(d)]=np.sqrt(p[s])
 B=np.zeros((3*n,d))
 for j in range(n): B[s+t+j,np.arange(d)]=w*p[j]*np.sqrt(n)
 beta=.57463960715152
 def apply(x):
    y=x[:-1]
    g=L.T@(L@y)
    if kind==0:
        return np.r_[g+w*x[-1]-2/beta*(B.T@(B@y)),w@y]
    return np.r_[g-1/beta*(B.T@(B@y)),0]
 if ret:return (apply,L,B,w,s,t)
 x=np.r_[w,kind==0]
 for i in range(60):
    y=apply(x)
    x=y+1.5*x
    x=x/np.linalg.norm(x)
 return 1+x@apply(x)

def blocks():
    # Filtered quadratic test vectors in the compressed band.
    # kind=0: phase zero Wick centered with constant. kind=1: holomorphic.
    # Use finite sums to model the multiplication form; no certified enclosure.
    for n in (32,64,96):
        for j in [0,n//4,n//2,3*n//4]:
            print("power iteration grid, shift, two sampled quotients",n,j/n,
                  mat(n,j,0),mat(n,j,1))

if __name__=="__main__":
    for n in (2**13,2**15,2**17):
        profile(n)
    search()
    blocks()
