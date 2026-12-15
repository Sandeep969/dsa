# 1992. Find All Groups of Farmland (Medium)

https://leetcode.com/problems/find-all-groups-of-farmland/

Binary grid where the blocks of 1s are rectangles that never touch, report each one's top left and bottom right cell.

- brute force: flood fill every component and take its bounding box, O(m*n) but more code
- key idea: the blocks are guaranteed to be rectangles, so no search is needed at all
- a cell is a top left corner when it is 1 and the cells above and to the left are 0 or off grid
- from that corner just walk down column j and right along row i to get the far corner
- no visited grid needed, the corner test alone keeps each block from being counted twice
- gotcha: walk down the starting column and right along the starting row, not the same line twice
- gotcha: check `i and land[i-1][j]` style guards before indexing, row 0 and column 0 have no neighbour
- checked against the flood fill on random grids built from non touching rectangles

O(m*n) time, O(1) extra space apart from the output.
