
class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        # Track all nodes that have at least one incoming edge
        has_incoming = set(dest for _, dest in edges)
        
        # Return all nodes from 0 to n-1 that have no incoming edges
        return [node for node in range(n) if node not in has_incoming]