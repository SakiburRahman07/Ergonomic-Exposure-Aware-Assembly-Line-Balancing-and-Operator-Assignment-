import sys
import os

# Ensure split_dag_v3 always finds stage0/labels even when invoked via pytest
if len(sys.argv) < 2 or not os.path.exists(os.path.join(sys.argv[1], 'IDU001V001.txt')):
    sys.argv = [sys.argv[0], 'stage0/labels']
