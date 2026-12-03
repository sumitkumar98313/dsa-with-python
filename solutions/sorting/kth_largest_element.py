"""
Problem: Kth Largest Element in an Array
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/kth-largest-element-in-an-array/

Approach:
- Sort the array in descending order
- The kth largest element is at index k - 1

Time Complexity: O(n log n)
Space Complexity: O(1) extra (in-place sort)
"""

def findKthLargest(nums, k):
    nums.sort(reverse=True)
    return nums[k - 1]


# Test cases
if __name__ == "__main__":
    print(findKthLargest([3, 2, 1, 5, 6, 4], 2))           # Expected: 5
    print(findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # Expected: 4