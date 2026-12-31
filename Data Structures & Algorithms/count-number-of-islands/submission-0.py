class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands = 0

        def flood(r, c):
            if (r < 0) or (r >= rows) or (c < 0) or (c >= cols) or (grid[r][c] == '0'):
                return None
            grid[r][c] = '0'
            flood(r + 1, c) 
            flood(r - 1, c)
            flood(r, c + 1)
            flood(r, c - 1)
            return True
        
        for r in range(rows):
            for c in range(cols):
                if flood(r, c):
                    islands += 1
                
        return islands
