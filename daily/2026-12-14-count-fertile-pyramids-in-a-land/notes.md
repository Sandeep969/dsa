# 2088. Count Fertile Pyramids in a Land (Hard)

https://leetcode.com/problems/count-fertile-pyramids-in-a-land/

Count every triangle of fertile cells in a binary grid, pointing down from an apex or up from one, as long as it spans more than a single row.

- brute force: try every apex and every height and check all the cells in that triangle, O(m^2 * n * m) ish and way too slow for 1000x1000
- key idea: let dp[i][j] be the tallest pyramid whose apex sits at (i, j), then a pyramid of height h needs height h-1 pyramids at the three cells diagonally and directly below
- so dp[i][j] = 1 + min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1]), and the three overlapping sub triangles cover exactly the next row of the big one
- an apex with dp value k contributes k-1 plots, since heights 2 through k all work, so just add dp[i][j] - 1 everywhere
- inverse pyramids are the same count on the vertically flipped grid, no second recurrence needed
- gotcha: cells outside the grid count as barren, so the first and last column are capped at height 1
- gotcha: a barren cell is height 0 and not skipped silently, it has to break the chain for everything above it
- gotcha: count plots of height 1 and you get m*n extra, the single cell is not a plot
- only the row below matters so one rolling array is enough

O(m * n) time, O(n) space.
