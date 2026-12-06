from collections import defaultdict


class Solution:

    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj: dict[int, list[int]] = defaultdict(list)
        balance: dict[int, int] = defaultdict(int)  # out_deg - in_deg

        for start, end in pairs:
            adj[start].append(end)
            balance[start] += 1
            balance[end] -= 1

        # Pick node with out - in == 1 if an open Eulerian path exists;
        # otherwise any node with outgoing edges starts a circuit.
        start_node = pairs[0][0]
        for node, diff in balance.items():
            if diff == 1:
                start_node = node
                break

        # Iterative Hierholzer's to avoid recursion depth limits on E = 10^5
        path: list[int] = []
        stack: list[int] = [start_node]

        while stack:
            u = stack[-1]
            if adj[u]:
                v = adj[u].pop()
                stack.append(v)
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]