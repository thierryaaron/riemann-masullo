"""Run a round-4 script (copied into review/) under python3 -I, with review/ on sys.path for its local imports."""
import sys, os, runpy
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); os.chdir(here)
script = sys.argv[1]; sys.argv = sys.argv[1:]
runpy.run_path(os.path.join(here, script), run_name='__main__')
