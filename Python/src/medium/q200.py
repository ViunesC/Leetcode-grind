from typing import List


class Solution:
    """
    Leetcode 200: Number of Islands
    """

    def numIslands(self, grid: List[List[str]]) -> int:
        self.grid = grid
        result = 0

        for r in range(len(self.grid)):
            for c in range(len(self.grid[0])):
                if self.grid[r][c] == "1":
                    result += 1
                    
                    # search and mark island to 0
                    self.islandUtil(r,c)

        return result

    def islandUtil(self, r, c):
        if r >= len(self.grid) or c >= len(self.grid[0]) or r < 0 or c < 0 or self.grid[r][c] == "0":
            return
        
        offset = [[0,1], [0,-1], [1,0], [-1,0]]

        self.grid[r][c] = "0"
        
        for _r, _c in offset:
            self.islandUtil(r+_r, c+_c)