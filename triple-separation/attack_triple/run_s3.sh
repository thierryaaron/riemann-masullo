#!/bin/bash
cd "$(dirname "$0")"
{ python3 s3_screens.py 1e3 4 2 1,2,3,4,5 3
  python3 s3_screens.py 1e5 4 2 1,2,3 3; } > s3_screens.out 2>&1
