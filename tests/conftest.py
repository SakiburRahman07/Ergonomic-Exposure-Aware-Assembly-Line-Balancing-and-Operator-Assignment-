import sys
import os

# Ensure split_dag_v3 always finds stage0/labels even when invoked via pytest
if len(sys.argv) < 2 or not os.path.exists(sys.argv[1]) or not os.path.isdir(sys.argv[1]):
    sys.argv = [sys.argv[0], 'stage0/labels']
