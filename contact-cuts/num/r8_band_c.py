# Round 8, Prop O13 for a != 1/2: per-zero averaged vertical excess of a zero ON the evaluation line Im zeta = c,
#   X(alpha,c) := M_V(c) - 2 pi G1(c,c),  V = |c| + delta  (delta -> 0),
# which is the main term of Prop O13 (exponent (d/2pi) X) when almost all zeros lie within delta of the line c.
# At c = 0, X = 0 exactly (Lemma 3.6a(a)).  Bound: X <= pi*alpha - 2 pi G1(c,c) = pi c^2/alpha.
import numpy as np, r7_band as RB
for a in (1.0,2.0,5.0,10.0):
    out=[]
    for c in (0.0,0.1,0.25,0.5,1.0,2.0):
        if abs(c)>=a: continue
        V=min(a,abs(c)+0.02)
        X=RB.M_V(c,a,V)-RB.twopiG1(c,c,a)
        out.append(f"c={c:4.2f}: X={X:7.4f} (bound pi c^2/a={np.pi*c*c/a:6.3f}, exponent d=1: {X/(2*np.pi):.4f})")
    print(f"alpha={a:5.1f}: "+" | ".join(out),flush=True)
print("near the edge |c| -> alpha:")
for a,c in ((1.0,0.9),(2.0,1.8),(5.0,4.5),(10.0,9.0),(10.0,5.0)):
    V=min(a,abs(c)+0.02); X=RB.M_V(c,a,V)-RB.twopiG1(c,c,a)
    print(f"alpha={a:5.1f} c={c:4.2f}: X={X:7.4f} (pi c^2/a={np.pi*c*c/a:6.3f}), exponent d=1: {X/(2*np.pi):.4f}",flush=True)
