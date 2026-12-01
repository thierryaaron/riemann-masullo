#!/bin/bash
# Driver for round5 (python-flint 0.9, mpmath).  At most two processes at a time, each under 20 minutes.
# Every output below is regenerated from the scripts in this folder.  Approximate total time: 12 minutes.
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
P="nice -n 10 timeout 1150 python3 -I"
# certified part (ball arithmetic), under a second
$P certify_blocks.py > certify_blocks.out
# 150-digit screens used by the deep numerics
$P hp_screens.py > hp_screens.out
# leading-order model and the even transfer
( for s in nu4 star; do $P leading_model.py $s; done
  for nu in 6.8110974178102487162397904286045 6.6110974178102487162397904286045; do $P leading_model.py nu $nu | grep -E "screen|1e4|1e12|1e20|1e30|  e "; done ) > leading_model.out
$P even_block_check.py > even_block_check.out
( $P check_even_response.py star_hp 1e12 6; $P check_even_response.py nu4_hp 1e12 6; $P check_even_response.py nu4_hp 1e30 5 ) > check_even_response.out
# structure of the hierarchical Gram
( for L in 1 2 3; do $P explore_jacobi.py star $L 1e6,1e12,1e24,1e48; done
  for sc in star nu4; do $P explore_jacobi.py $sc 3 1e6,1e24,1e96; $P explore_jacobi.py $sc 3 1e12 bessel 1e-12; done
  $P explore_jacobi.py star 3 1e12 bessel 1e-40 ) > explore_jacobi.out
( $P explore_A.py star 2 1e12 1e24; $P explore_A.py star_hp 2 1e12 1e24 0.05 bessel dressed; $P explore_A.py nu4_hp 2 1e12 1e24 0.05 bessel dressed ) > explore_A.out &
( for sc in star nu4; do $P check_decay.py $sc 4 1e8,1e16,1e32 0.05; $P check_decay.py $sc 4 1e16 1e-8; done ) > check_decay.out
wait
( for sc in star_hp nu4_hp; do $P check_decay.py $sc 4 1e32 0.05; $P check_decay.py $sc 4 1e32 1e-8; done ) > check_decay_hp.out &
( for sc in star nu4; do $P fd_numerics.py $sc 1e6,1e12,1e20 1,2,3,4,6,8 0.05; $P fd_numerics.py $sc 1e6,1e12 2,4,6 1e-4,1e-12; done ) > fd_numerics.out
wait
$P explore_scaling.py star 1e12 3 > explore_scaling.out
echo done
