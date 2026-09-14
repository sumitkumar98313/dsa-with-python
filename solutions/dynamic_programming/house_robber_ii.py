"""
Problem: House Robber II
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/house-robber-ii/

Approach:
- Houses are in a circle so first and last are adjacent
- Split into two subproblems:
  Case 1: Rob houses 0 to n-2
  Case 2: Rob houses 1 to n-1
- Return max of both cases

Time Complexity: O(n)
Space Complexity: O(1)
"""

def rob(nums):
    if len(nums) == 1:
        return nums[0]

    def robLinear(nums):
        prev2 = 0
        prev1 = 0
        for money in nums:
            current = max(prev1, prev2 + money)
            prev2 = prev1
            prev1 = current
        return prev1

    return max(robLinear(nums[:-1]), robLinear(nums[1:]))


# Test cases
if __name__ == "__main__":
    print(rob([2,3,2]))      # Expected: 3
    print(rob([1,2,3,1]))    # Expected: 4
    print(rob([1,2,3]))      # Expected: 3