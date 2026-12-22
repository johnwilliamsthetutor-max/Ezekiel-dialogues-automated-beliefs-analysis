#!/usr/bin/env python3
"""Print progress and the next N unwritten assignments (singles, then pairs)."""
import os, sys, itertools
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ids = [f"{i:03}" for i in range(1, 31)]
# Scope: the 30 singles, the pairs already written, and the pairs chosen in
# selected_pairs.txt. No other pair is run.
chosen = [l.split()[0] for l in open("selected_pairs.txt") if l.strip()]
pairs = chosen + [p for p in (f"{a}-{b}" for a, b in itertools.combinations(ids, 2))
                  if p not in chosen and os.path.exists(f"pairs/{p[:3]}/{p}.md")]
jobs = [(i, f"readings/{i}.md") for i in ids] + [(p, f"pairs/{p[:3]}/{p}.md") for p in pairs]
todo = [j for j, f in jobs if not os.path.exists(f)]
print(f"{len(jobs)-len(todo)}/{len(jobs)} done")
print(*todo[:int(sys.argv[1]) if len(sys.argv) > 1 else 5])
