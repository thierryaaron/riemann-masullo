#!/bin/bash
cd "$(dirname "$0")"
{
echo "# 60-digit screens.  Prediction (report section 2): Phi bounded iff rho > 2(beta-1)/beta = 2/3 (s=2.5), 0.4 (s=2.25), 6/7 (s=2.75);"
echo "# otherwise growth like the bump B ~ h^-((beta-1)-(beta/2)rho)"
python3 triple_screens.py 2.5 0.75 0.05 perfectHP asym 1e-32,1e-64,1e-128,1e-256
python3 triple_screens.py 2.5 0.75 0.05 perfectHP sym 1e-128
python3 triple_screens.py 2.5 0.70 0.05 perfectHP asym 1e-32,1e-64,1e-128,1e-256
python3 triple_screens.py 2.5 0.62 0.05 perfectHP asym 1e-32,1e-64,1e-128,1e-256
python3 triple_screens.py 2.5 0.55 0.05 perfectHP asym 1e-32,1e-64,1e-128
python3 triple_screens.py 2.25 0.5 0.05 perfectHP asym 1e-32,1e-64,1e-128
python3 triple_screens.py 2.25 0.3 0.05 perfectHP asym 1e-32,1e-64,1e-128
python3 triple_screens.py 2.75 0.9 0.05 perfectHP asym 1e-32,1e-64
python3 triple_screens.py 2.75 0.8 0.05 perfectHP asym 1e-32,1e-64
} > hp.out 2>&1
