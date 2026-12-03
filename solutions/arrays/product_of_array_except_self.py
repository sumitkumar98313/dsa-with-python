
"""
Problem: Product of Array Except Self
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/product-of-array-except-self/

Approach:
- Calculate the product of elements to the left of each index.
- Multiply each result by the product of elements to the right.
- Do not use division.

Time Complexity: O(n)
Space Complexity: O(1) extra space, excluding the result list
"""

def productExceptSelf(nums):
    n = len(nums)
    result = [1] * n

    leftProduct = 1

    for i in range(n):
        result[i] = leftProduct
        leftProduct *= nums[i]

    rightProduct = 1

    for i in range(n - 1, -1, -1):
        result[i] *= rightProduct
        rightProduct *= nums[i]

    return result


if __name__ == "__main__":
    nums1 = [1, 2, 3, 4]
    print(productExceptSelf(nums1))
    # Expected: [24, 12, 8, 6]

    nums2 = [-1, 1, 0, -3, 3]
    print(productExceptSelf(nums2))
    # Expected: [0, 0, 9, 0, 0]
