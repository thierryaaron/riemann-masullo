# exploratory (plain mpmath, NOT part of any proof): homogeneous model phi=-|x|^beta + constant,
# triple at scale 1, perfect screen at scale r; far field (lam, kappa) of a triple lift vs r.
import mpmath as mp, sys
mp.mp.dps = 80
s = mp.mpf(sys.argv[1]); beta = s-1
hp = {l.split()[0]: (mp.mpf(l.split()[1]), mp.mpf(l.split()[2])) for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'attack_triple', 'screens_hp.txt'))}
mu, nu = hp[sys.argv[1]]
def solve(nodes, data):
    n=len(nodes); A=mp.matrix(n+1,n+1); b=mp.matrix(n+1,1)
    for i in range(n):
        for j in range(n): A[i,j] = -abs(nodes[i]-nodes[j])**beta
        A[i,n]=1; A[n,i]=1; b[i]=data[i]
    q=mp.lu_solve(A,b); return [q[i] for i in range(n)], q[n]
tri=[mp.mpf(-1)/2, mp.mpf(-1)/5, mp.mpf(1)/2]
for e in range(1,13,1):
    r=mp.mpf(10)**e
    nodes = tri + [r,-r,mu*r,-mu*r,nu*r,-nu*r]
    for z in (0,1):
        data=[1 if i==z else 0 for i in range(len(nodes))]
        c,lam=solve(nodes,data)
        M1=mp.fsum(c[i]*nodes[i] for i in range(len(nodes)))
        M2=mp.fsum(c[i]*nodes[i]**2 for i in range(len(nodes)))
        print(f"s={s} r=1e{e} z={z}: lam={mp.nstr(lam,4)} M1={mp.nstr(M1,4)} M1*r^(1-beta)... M1/r^(beta-2)={mp.nstr(M1/r**(beta-2),4)} M2={mp.nstr(M2,4)}")
