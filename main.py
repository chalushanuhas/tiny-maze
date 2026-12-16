
import heapq
import itertools
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
for row in os.scandir('/input') :
    sys.stdout = open(row.path.replace('in','out'),'w')
    for start in re.split('\d.*', open(row).read() )[2:]:
        dist = [-(row>',') for row in start +',' *100]
        queue = deque([start.find('E')])
        while queue:
            node = queue.popleft()
            for nxt in node + start.find('\n', 1), node - start.find('\n', 1), node - 1, node + 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[start.find('S')] + 1 or - 1)
