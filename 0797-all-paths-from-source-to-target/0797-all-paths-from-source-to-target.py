class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        n = len(graph)

        u = 0
        v = n - 1

        res = []

        def solve(start, v, path):

            if start == v:
                return True

            for end in graph[start]:

                path.append(end)

                if solve(end, v, path):
                    res.append(path.copy())

                path.pop()

        solve(u, v, [u])
        return res