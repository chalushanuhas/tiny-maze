
import math
import os
import re
import sys
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
for row in os.scandir('/input') :
    sys.stdout = open(row.path.replace('in','out'),'w')
    for rows in re.split('\d.*', open(row).read())[2:]:
        d = rows.find('\n', 1)
        start = rows.find('S')
        rows += ','*d
        dist = [- (row>',') for row in rows]
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + d, node - d, node -1, node + 1:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('E')]) 