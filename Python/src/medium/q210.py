from collections import deque


class Solution:
    """
    Leetcode 210: Course Schedule II
    """

    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adj_list = {i:[] for i in range(numCourses)}
        in_degree = [0] * numCourses

        # init the graph and counters
        for a, b in prerequisites:
            adj_list[b].append(a)
            in_degree[a] += 1

        # topo sort the graph
        result = []
        que = deque()

        for i,e in enumerate(in_degree):
            # put all node with in_degree=0 into queue
            if e == 0:
                que.appendleft(i)

        while que:
            curr = que.pop()
            result.append(curr)

            for connected in adj_list[curr]:
                in_degree[connected] -= 1
                if in_degree[connected] == 0:
                    que.appendleft(connected)

        return result if len(result) == numCourses else []