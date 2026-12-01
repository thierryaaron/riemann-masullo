#!/bin/bash
cd "$(dirname "$0")"
{
python3 triple_screens.py 2.5 0.75 0.05 perfect sym 1e-8,1e-16,1e-32,1e-64,1e-128
python3 triple_screens.py 2.5 0.75 0.05 perfect asym 1e-8,1e-16,1e-32,1e-64,1e-128
python3 triple_screens.py 2.5 0.75 0.05 untuned asym 1e-16,1e-32,1e-64
python3 triple_screens.py 2.25 0.75 0.05 perfect asym 1e-16,1e-32,1e-64
python3 triple_screens.py 2.75 0.9 0.05 perfect asym 1e-16,1e-32
} > triple_screens.out 2>&1
