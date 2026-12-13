import re, glob
d, = glob.glob('/input/*')
out = open(d.replace('in', 'out'), 'w')
for rows in re.split('\d.*', open(d).read())[2:]:
    n = rows.find('\n', 1)
    rows += '#' * n
    dist = {rows.find('S'): 0}
    queue = list(dist)
    for node in queue:
     for nxt in node + 1, node + n, node - 1, node - n:
        if not nxt in dist and rows[nxt] > '#':
         dist[nxt] = dist[node] + 1
         queue.append(nxt)
    print(dist.get(rows.find('E'), - 1), file = out)
