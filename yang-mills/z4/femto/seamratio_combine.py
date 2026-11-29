"""seamratio_combine.py -- adds the node contributions -beta*w*<dS> from seamratio_v4 partial result files
of one measurement, checks that every node 0..Q-1 appears exactly once, and prints log Gamma with the
quadrature-summed binned error. Usage: python3 seamratio_combine.py beta Q file1 file2 ..."""
import sys, re, math
beta, Q = float(sys.argv[1]), int(sys.argv[2])
nodes = {}
for f in sys.argv[3:]:
    for line in open(f):
        m = re.search(r"node=(\d+) a=\S+ w=(\S+) <dS>=(\S+) \+- (\S+)", line)
        if m:
            i = int(m.group(1)); assert i not in nodes, f"node {i} twice"
            nodes[i] = (float(m.group(2)), float(m.group(3)), float(m.group(4)))
assert sorted(nodes) == list(range(Q)), f"nodes present: {sorted(nodes)}"
lg = sum(-beta * w * m for w, m, e in nodes.values())
err = math.sqrt(sum((beta * w * e) ** 2 for w, m, e in nodes.values()))
print(f"log Gamma = {lg:.5f} +- {err:.5f}; Gamma = {math.exp(lg):.5f}")
