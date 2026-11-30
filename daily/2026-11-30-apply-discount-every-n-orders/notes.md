# 1357. Apply Discount Every n Orders (Medium)

https://leetcode.com/problems/apply-discount-every-n-orders/

Build a cashier that totals each customer's bill from a price list and knocks a percentage off every nth customer.

- brute force: for each item scan the products list to find its price, O(len(products)) per lookup
- key idea: put products into a dict id -> price once in the constructor, then each lookup is O(1)
- keep a running customer counter, discount when count % n == 0
- gotcha: increment the counter before checking, the 3rd customer is count 3 not 2
- multiply by (100 - discount) before dividing by 100 to keep floats clean
- n = 1 means every bill is discounted, discount 100 makes it free

O(k) per getBill where k is items in the bill, O(p) space for the price map.
