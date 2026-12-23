class Solution:
    def isPossible(self, n: int, edges: list[list[int]]) -> bool:
        G = [set() for i in range(n)]
        for i,j in edges:
            G[i-1].add(j-1)
            G[j-1].add(i-1)
        odd = [i for i in range(n) if len(G[i]) % 2]

        def find(a,b):
            return a not in G[b]

        if len(odd) == 2:
            a, b = odd
            return any(find(a,i) and find(b,i) for i in range(n))

        if len(odd) == 4:
            a,b,c,d = odd
            return  find(a,b) and find(c,d) or \
                    find(a,c) and find(b,d) or \
                    find(a,d) and find(c,b)
        return len(odd) == 0