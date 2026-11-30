# 15. Best Time to Buy and Sell Stock (Easy)

https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Pick one day to buy and a later day to sell, return the biggest profit possible (or 0).

- brute force: try every buy/sell pair, O(n^2)
- key idea: walk left to right keeping the cheapest price seen so far
- at each day the best sale is today minus that running min, keep the max of those
- it's basically a sliding window where the left edge jumps to any new low
- gotcha: update the min before computing profit is fine since selling the same day just gives 0
- answer never goes below 0, so start best at 0

O(n) time, O(1) space.
