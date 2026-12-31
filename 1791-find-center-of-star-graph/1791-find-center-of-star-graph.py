class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        u1, v1 = edges[0]
        u2, v2 = edges[1]
        return u1 if u1 == u2 or u1 == v2 else v1