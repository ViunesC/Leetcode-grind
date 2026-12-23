from collections import deque


class Solution:
    """
    Leetcode 130: Surrounded Regions
    """

    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        self.mark_not_surrounded(board)

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == "O":
                    board[r][c] = "X"

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == "#":
                    board[r][c] = "O"

    def mark_not_surrounded(self, board: list[list[str]]):
        q = deque()

        for r in range(len(board)):
            if board[r][0] == "O":
                q.appendleft((r, 0))

            if board[r][len(board[0]) - 1] == "O":
                q.appendleft((r, len(board[0]) - 1))

        for c in range(len(board[0])):
            if board[0][c] == "O":
                q.appendleft((0, c))

            if board[len(board) - 1][c] == "O":
                q.appendleft((len(board) - 1, c))

        while q:
            x, y = q.pop()
            board[x][y] = "#"

            for _x, _y in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
                if (
                    x + _x < 0
                    or x + _x == len(board)
                    or y + _y < 0
                    or y + _y == len(board[0])
                    or board[x + _x][y + _y] != "O"
                ):
                    continue

                q.appendleft((x+_x, y+_y))
