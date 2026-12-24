from typing import List
from collections import deque

class Solution:
    """
    Leetcode 399: Evaluate Division
    """

    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = self.build_graph(equations, values)

        return [self.trace_query(graph, q) for q in queries]

    def build_graph(self, equations: List[List[str]], values: List[float]) -> dict:
        graph = {}

        for i, [x, y] in enumerate(equations):
            if x not in graph:
                graph[x] = []
            if y not in graph:
                graph[y] = []

            graph[x].append((y, values[i]))
            graph[y].append((x, 1/values[i]))

        return graph

    def trace_query(self, graph: dict, query: List[str]):
        if query[0] not in graph or query[1] not in graph:
            return -1.0

        que = deque([(query[0], 1.0)])
        visited = {query[0]}

        while que:
            curr, prod = que.pop()
            if curr == query[1]:
                return prod

            visited.add(curr)
            adj_nodes = graph[curr]

            for node in adj_nodes:
                if node[0] not in visited:
                    que.appendleft((node[0], prod*node[1]))

        return -1.0