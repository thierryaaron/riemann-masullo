# Continuation of b3_indep.py (same functions), for the rows the 20-minute limit of b3_indep.py does not reach:
# eta0 = 0.3 with the exact Gram norm at delta = 1e-4, 1e-6, 0, and eta0 = 0.15 (no Gram) at every delta.
import sys, time
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import mpmath as mp
import b3_indep as B
mp.mp.dps = 45
t0 = time.time()
hdr = ("   delta  | interp: max|Xi(z_p)-1_K| |Xi'(P1)| cont-jump | mu(t1) mu(t2) | sup_{|Im|<=a+eta0/2}|Xi| sup_dS|Xi| sup_dS|Xi'| |"
       " L0(1+e^mu1+e^mu2) ratio | true ||Pi'_K||_H2  sup|Xi|+sup|Xi'|  factor | ||jet'(P1)||_{H2*} | #jets")
print("=== eta0 = 0.3 (continued, Gram at 45 digits) ==="); print(hdr)
for dl in (1e-4, 1e-6, 0.0):
    B.run(dl, 0.3, do_gram=True)
print("\n=== eta0 = 0.15 (no Gram) ==="); print(hdr)
for dl in (0.3, 0.1, 3e-2, 1e-2, 1e-3, 1e-4, 1e-6, 0.0):
    B.run(dl, 0.15, do_gram=False)
print(f"\nelapsed {time.time() - t0:.0f} s")
