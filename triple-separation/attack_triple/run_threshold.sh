#!/bin/bash
cd "$(dirname "$0")"
{
echo "# predicted: Phi bounded iff rho > 2(beta-1)/beta (2/3 at s=2.5, 0.4 at s=2.25); else growth h^-((beta-1)-(beta/2)rho)"
python3 triple_screens.py 2.5 0.70 0.05 perfect asym 1e-32,1e-64,1e-128
python3 triple_screens.py 2.5 0.62 0.05 perfect asym 1e-32,1e-64,1e-128
python3 triple_screens.py 2.5 0.55 0.05 perfect asym 1e-32,1e-64,1e-128
python3 triple_screens.py 2.25 0.5 0.05 perfect asym 1e-32,1e-64,1e-128
python3 triple_screens.py 2.25 0.3 0.05 perfect asym 1e-32,1e-64,1e-128
} > threshold.out 2>&1
