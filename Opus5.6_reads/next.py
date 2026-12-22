#!/usr/bin/env python3
"""Print progress and the next N unwritten assignments (singles, then pairs)."""
import os, sys, itertools
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ids = [f"{i:03}" for i in range(1, 31)]
jobs = [(i, f"readings/{i}.md") for i in ids] + \
       [(f"{a}-{b}", f"pairs/{a}/{a}-{b}.md") for a, b in itertools.combinations(ids, 2)]
todo = [j for j, f in jobs if not os.path.exists(f)]
print(f"{len(jobs)-len(todo)}/{len(jobs)} done")
print(*todo[:int(sys.argv[1]) if len(sys.argv) > 1 else 5])
