import sys

def alcanca_todos(adj, n):
    visitado = [False] * (n + 1)
    visitado[1] = True
    pilha = [1]
    cont = 1
    while pilha:
        u = pilha.pop()
        for w in adj[u]:
            if not visitado[w]:
                visitado[w] = True
                cont += 1
                pilha.append(w)
    return cont == n

def main():
    data = sys.stdin.read().split()
    pos = 0
    out = []
    while True:
        n = int(data[pos]); m = int(data[pos + 1]); pos += 2
        if n == 0 and m == 0:
            break
        g = [[] for _ in range(n + 1)]
        gr = [[] for _ in range(n + 1)]
        for _ in range(m):
            v = int(data[pos]); w = int(data[pos + 1]); p = int(data[pos + 2])
            pos += 3
            g[v].append(w)
            gr[w].append(v)
            if p == 2:
                g[w].append(v)
                gr[v].append(w)
        out.append("1" if alcanca_todos(g, n) and alcanca_todos(gr, n) else "0")
    print("\n".join(out))

main()