class UnionFind:
    def __init__(self, n):
        self.padre = list(range(n))
        self.rango = [0] * n

    def find(self, x):
        if self.padre[x] != x:
            self.padre[x] = self.find(self.padre[x])
        return self.padre[x]

    def union(self, x, y):
        rx = self.find(x)
        ry = self.find(y)

        if rx != ry:
            if self.rango[rx] > self.rango[ry]:
                self.padre[ry] = rx
            elif self.rango[rx] < self.rango[ry]:
                self.padre[rx] = ry
            else:
                self.padre[ry] = rx
                self.rango[rx] += 1


def kruskal(n, aristas):
    aristas.sort(key=lambda x: x[2])
    uf = UnionFind(n)
    mst = []

    for u, v, peso in aristas:
        if uf.find(u) != uf.find(v):
            uf.union(u, v)
            mst.append((u, v, peso))

    return mst
