from collections import deque


class Solution:
    """
    Leetcode 207: Course Schedule
    """

    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adjList = {i:[] for i in range(numCourses)}
        in_degree = [0] * numCourses

        # b -> a, contruct an edge
        for a, b in prerequisites:
            adjList[b].append(a)
            in_degree[a] += 1

        # Topological Sorting
        que = deque()

        for i, d in enumerate(in_degree):
            if d == 0:
                que.appendleft(i)

        removed = 0
        while que:
            curr = que.pop()
            removed += 1

            for connected in adjList[curr]:
                in_degree[connected] -= 1

                # process it in next iteration
                if in_degree[connected] == 0:
                    que.appendleft(connected)

        return removed == numCourses