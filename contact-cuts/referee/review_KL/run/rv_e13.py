import sys, os
sys.argv = sys.argv[:1]
import e13_nearbd as E
jobs = [(20.0, 8, 6.0, 0.5, 'maxs2', 'contact'), (20.0, 8, 6.0, 0.5, 'maxs2', 'shadow'),
        (20.0, 8, 6.0, 0.0, 'maxs2', 'contact'), (30.0, 8, 6.0, 0.5, 'max', 'shadow'),
        (30.0, 8, 6.0, 0.0, 'maxs2', 'shadow'), (40.0, 8, 6.0, 0.5, 'max', 'contact')]
for j in jobs:
    print(E.run(j), flush=True)
