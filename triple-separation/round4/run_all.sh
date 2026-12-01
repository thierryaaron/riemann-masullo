#!/bin/bash
# Reproduces every output of round 4 (nice -n 10, sequential).  Ball arithmetic: python-flint 0.9.0.
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
N="nice -n 10 timeout 1700"
$N python3 certify_s3.py 30 400 > certify_s3.out                       # [P+C] computer-checked inputs
$N python3 check_kernel.py > check_kernel.out                           # [N] series vs Lean integral
$N python3 explore_hom.py > explore_hom.out                             # [N] mu_inf, floating
$N python3 solve_r2.py 1e3 2 6 fixed > repro_E4_phi_1e3.out             # [N] reproduces bs16_phi_1e3.out
for a in "1e2 2 7" "1e4 2 5" "1e5 2 5" "30 2 8"; do $N python3 solve_r2.py $a fixed; done > locality_scan.out
for a in "30 6" "1e2 6" "1e3 6" "1e5 5" "1e8 4"; do $N python3 jac_check.py $a; done > jac_check.out
for a in "1e2 8" "1e3 8" "1e4 7" "1e5 7" "1e8 6" "1e12 5"; do $N python3 profile.py $a; done > profiles_nu4.out
$N python3 even_mode.py 1e12 1 8 inf > even_mode_1e12_inf.out
$N python3 even_mode.py 1e12 1 6 r2 > even_mode_1e12_r2.out
$N python3 even_mode.py 1e9 1 7 inf > even_mode_1e9_inf.out
$N python3 even_mode.py 1e10 1 7 inf > even_mode_1e10_inf.out
$N python3 even_scan.py 3.2,3.5,4,5,6,8,12,20 1e4,1e8 > even_scan.out
$N python3 even_scan.py 6.5,6.6,6.7,6.8 1e3,1e5,1e8,1e12 >> even_scan.out
$N python3 even_scan2.py 4,6.5,6.6,6.65,6.7,6.8 1e4,1e12 6 > even_scan2.out
for R in 1e3 1e5 1e12 1e20; do $N python3 fix_family.py 6.67 $R 1 7; done > fix_family_667.out
for R in 1e3 1e12; do $N python3 fix_family.py 4 $R 1 7; done > fix_family_4.out
$N python3 certify_s3_star.py 30 500 > certify_s3_star.out                # [P+C] s=3 perfect screen (value+dipole)
$N python3 branch2.py > branch2.out                                     # [revised after review] now under nice and timeout
$N python3 even_eq.py > even_eq.out                                     # [revised after review] now under nice and timeout
$N python3 branch2_profile.py 4,6,6.717,7.5 1e4,1e12 6 > branch2_profile.out
NUS=6.7110974178102487162397904286
$N python3 branch2_profile.py $NUS 1e4,1e12 6 > branch2_profile_star.out
for R in 1e3 1e12 1e30; do $N python3 fix_family.py $NUS $R 1 7 1.45; done > fix_family_star.out   # (R0=1e30, L>=5 needs PRECF=1.6)
PRECF=1.6 $N python3 fix_family.py $NUS 1e30 5 8 1.45 > fix_family_star_1e30.out
echo done
