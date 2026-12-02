import sys
import heapq

def main():
    data = sys.stdin.read().split()
    pos = 0
    total = len(data)
    out = []
    INF = float("inf")
    while pos + 1 < total:
        c = int(data[pos]); v = int(data[pos + 1]); pos += 2
        adj = [[] for _ in range(c + 1)]
        for _ in range(v):
            a = int(data[pos]); b = int(data[pos + 1]); g = int(data[pos + 2])
            pos += 3
            adj[a].append((b, g))
            adj[b].append((a, g))

        dist = [[INF, INF] for _ in range(c + 1)]
        dist[1][0] = 0
        heap = [(0, 1, 0)]
        while heap:
            d, u, p = heapq.heappop(heap)
            if d > dist[u][p]:
                continue
            q = 1 - p
            for w, g in adj[u]:
                nd = d + g
                if nd < dist[w][q]:
                    dist[w][q] = nd
                    heapq.heappush(heap, (nd, w, q))

        out.append(str(dist[c][0] if dist[c][0] != INF else -1))
    print("\n".join(out))

main()