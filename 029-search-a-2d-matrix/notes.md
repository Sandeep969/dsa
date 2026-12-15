# 29. Search a 2D Matrix (Medium)

https://leetcode.com/problems/search-a-2d-matrix/

Each row is sorted and every row starts above where the previous one ended, so say whether a value is in the grid.

- brute force: scan all cells, O(m*n)
- key idea: the rows laid end to end are just one sorted array, so do a single binary
  search over indices 0..m*n-1
- index k maps to `matrix[k // n][k % n]`, n = number of columns
- two binary searches (find the row, then search it) also works but this is less code
- gotcha: use n (columns) for the divmod, mixing up m and n still passes some square tests
- gotcha: `hi = m*n - 1` inclusive, with `lo <= hi` in the loop

O(log(m*n)) time, O(1) space.
