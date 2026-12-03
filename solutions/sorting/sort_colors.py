"""
Problem: Sort Colors
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/sort-colors/

Approach:
- Dutch National Flag algorithm with three pointers
- i marks the end of the 0s region, k marks the start of the 2s region
- j scans the array: swap 0 to the left, swap 2 to the right, skip 1
- Single pass, sorted in place

Time Complexity: O(n)
Space Complexity: O(1)
"""

def sortColors(nums):
    i = 0
    j = 0
    k = len(nums) - 1

    while j <= k:
        if nums[j] == 0:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j += 1
        elif nums[j] == 1:
            j += 1
        else:
            nums[j], nums[k] = nums[k], nums[j]
            k -= 1


# Test cases
if __name__ == "__main__":
    a = [2, 0, 2, 1, 1, 0]
    sortColors(a)
    print(a)  # Expected: [0, 0, 1, 1, 2, 2]

    b = [2, 0, 1]
    sortColors(b)
    print(b)  # Expected: [0, 1, 2]