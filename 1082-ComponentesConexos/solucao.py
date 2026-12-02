import sys

def main():
    data = sys.stdin.read().split()
    pos = 0
    n = int(data[pos]); pos += 1
    out = []
    for case in range(1, n + 1):
        v = int(data[pos]); e = int(data[pos + 1]); pos += 2
        adj = [[] for _ in range(v)]
        for _ in range(e):
            a = ord(data[pos]) - 97
            b = ord(data[pos + 1]) - 97
            pos += 2
            adj[a].append(b)
            adj[b].append(a)

        visited = [False] * v
        out.append(f"Case #{case}:")
        count = 0
        for s in range(v):
            if visited[s]:
                continue
            count += 1
            comp = []
            stack = [s]
            visited[s] = True
            while stack:
                u = stack.pop()
                comp.append(u)
                for w in adj[u]:
                    if not visited[w]:
                        visited[w] = True
                        stack.append(w)
            comp.sort()
            out.append("".join(chr(97 + x) + "," for x in comp))
        out.append(f"{count} connected components")
        out.append("")
    print("\n".join(out))

main()