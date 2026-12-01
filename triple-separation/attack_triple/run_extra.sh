#!/bin/bash
cd "$(dirname "$0")"
python3 s3_screens.py 1e5 4 2 4,5 3 > s3_screens_R1e5.out 2>&1
python3 background_check.py 0.02 0.05 2.5 1e-32,1e-64 > background_check.out 2>&1
