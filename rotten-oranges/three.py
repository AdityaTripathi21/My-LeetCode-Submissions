"""You are given an m x n grid where each cell can have one of three values:

0 representing an empty cell,
1 representing a fresh orange, or
2 representing a rotten orange.
Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.

Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return -1.

m == grid.length
n == grid[i].length
1 <= m, n <= 10
grid[i][j] is 0, 1, or 2.

need to use multi-source bfs rather than dfs. dfs would explore far as it can however we need to keep going minute by minute and not just down as far as possible, so one orange can only infect its neighbors in a minute, and then it's done, and then we have to see what its neighbors can infect in the next minute. Since multiple oranges can infect other oranges every minute, we need to run bfs from every orange that's infected. We use a queue for bfs, so while the queue isn't empty, there's still oranges that are infected and can infect other oranges. However, when will we know to stop? When every orange is infected, or there's no more oranges that can infect other oranges, so when the queue is empty. We also have to keep track of what oranges are infected initially, so we can loop through the graph once and add them to our queue to start. Also have to keep track of fresh oranges"""

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        fresh = 0
        q = deque([])   # type: ignore
        mins = 0

        r, c = len(grid), len(grid[0])
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 2:
                    q.append((i, j))
                if grid[i][j] == 1:
                    fresh += 1
        
        while q and fresh > 0:
            len_q = len(q)
            for i in range(len_q):
                row, col = q.popleft()
                directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
                for dr, dc in directions:
                    new_r = row + dr
                    new_c = col + dc
                    if (new_r >= 0 and new_r < r and new_c >= 0 and 
                        new_c < c and grid[new_r][new_c] == 1):
                        q.append((new_r, new_c))
                        grid[new_r][new_c] = 2
                        fresh -= 1
            mins += 1
        
        if fresh == 0:
            return mins
        return -1
                        
                

        