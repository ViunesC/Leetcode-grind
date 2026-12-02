class Solution:
    """
    Leetcode 51: N-Queens
    """

    path: list[str]
    results: list[list[str]]

    def solveNQueens(self, n: int) -> list[list[str]]:
        self.path, self.results = ["." * n for _ in range(n)], []
        
        # use set to check, reduce overall worst complexity from O(n^2 * n!) to O(n*n!)
        self.cols, self.dig1, self.dig2 = set(), set(), set()

        self.backTrack(n, 0)

        return self.results
    
    def backTrack(self, n: int, r: int):
        if r == n:
            # found valid placement
            self.results.append(self.path.copy())
            return
        
        for c in range(n):
            if self.isValidPos(r, c):
                # place Queen
                self.path[r] = self.path[r][:c] + "Q" + self.path[r][c+1:]
                self.cols.add(c)
                self.dig1.add(r-c)
                self.dig2.add(r+c)

                self.backTrack(n, r+1)
                self.path[r] = self.path[r][:c] + "." + self.path[r][c+1:]
                self.cols.remove(c)
                self.dig1.remove(r-c)
                self.dig2.remove(r+c)
    
    def isValidPos(self, r, c) -> bool:
        # check vertical and diagonal
        return not (c in self.cols or r - c in self.dig1 or r + c in self.dig2)


if __name__ == "__main__":
    sol = Solution()
    print(sol.solveNQueens(4))