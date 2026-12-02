import sys
from collections import deque

def bfs(adj, src):
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in dist:
                dist[w] = dist[u] + 1
                q.append(w)
    return dist

def main():
    data = sys.stdin.read().split()
    p, l = int(data[0]), int(data[1])
    adj = {}
    pos = 2
    for _ in range(l):
        a, b = data[pos], data[pos + 1]
        pos += 2
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)

    d1 = bfs(adj, "Entrada")
    d2 = bfs(adj, "*")
    print(d1["*"] + d2["Saida"])

main()