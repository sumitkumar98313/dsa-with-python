"""
Problem: Sort Colors
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/sort-colors/

Approach:
- Use three pointers: low, mid, and high.
- low is used for placing 0.
- mid is used to check the current element.
- high is used for placing 2.
- If the current element is 0, swap it with low.
- If it is 1, just move mid.
- If it is 2, swap it with high.

Time Complexity: O(n)
Space Complexity: O(1)
"""

def sortColors(nums):
    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1

        elif nums[mid] == 1:
            mid += 1

        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1


# Test cases
if __name__ == "__main__":
    nums1 = [2, 0, 2, 1, 1, 0]
    sortColors(nums1)
    print(nums1)  # Expected: [0, 0, 1, 1, 2, 2]

    nums2 = [2, 0, 1]
    sortColors(nums2)
    print(nums2)  # Expected: [0, 1, 2]