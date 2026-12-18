# 3500. Minimum Cost to Divide Array Into Subarrays (Hard)

https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/

Cut the array into pieces, each piece costs (prefix sum of nums up to its end + k * its index) times its cost sum, minimize the total.

- brute force: try all 2^(n-1) ways to cut, fine for tiny n only
- the annoying part is the k * i term, a plain dp would need to track how many pieces came before
- key idea: k * i * cost(piece i) summed over all pieces equals k * sum of (cost from each piece start to the end of the array)
- that works because a piece starting at l gets counted once by itself and once for every later piece, which is exactly its index
- so each piece starting at l just pays k * (pc[n] - pc[l]) and the index disappears
- dp[r] = min over l of dp[l] + pn[r] * (pc[r] - pc[l]) + k * (pc[n] - pc[l])
- n <= 1000 so the O(n^2) loop is fine, convex hull trick would get it to O(n) but not needed
- checked against the brute force on random small arrays

O(n^2) time, O(n) space.
