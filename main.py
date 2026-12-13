
import re
import heapq
import math
import glob
a, = glob.glob('/input/*')
options = open(a.replace('in', 'out'), 'w')
for dist in re.split('\d.*', open(a).read())[2:]:
    line = dist.find('\n', 1)
    source = dist.find("S")
    dist+= " " * line
    best = {source: 0}
    heap = [(0, source)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > best.get(node, math.inf):
            continue
        for nxt in node + line, node - line, node - 1, node + 1:
            nd = d + 1
            if dist[nxt] > "-" and nd < best.get(nxt, math.inf):
                best[nxt] = nd
                heapq.heappush(heap, (nd, nxt))
    print(best.get(dist.find("E"), - 1), file = options)