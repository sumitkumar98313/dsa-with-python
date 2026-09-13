"""
Problem: Maximum Product Subarray
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/maximum-product-subarray/

Approach:
- Track currentMax and currentMin at each step
- If num is negative, swap currentMax and currentMin
- Update both using max/min of num alone or extended subarray

Time Complexity: O(n)
Space Complexity: O(1)
"""

def maxProduct(nums):
    currentMax = nums[0]
    currentMin = nums[0]
    answer = nums[0]

    for i in range(1, len(nums)):
        num = nums[i]
        if num < 0:
            currentMax, currentMin = currentMin, currentMax
        currentMax = max(num, currentMax * num)
        currentMin = min(num, currentMin * num)
        answer = max(answer, currentMax)

    return answer


# Test cases
if __name__ == "__main__":
    print(maxProduct([2,3,-2,4]))    # Expected: 6
    print(maxProduct([-2,0,-1]))     # Expected: 0
    print(maxProduct([-2,3,-4]))     # Expected: 24