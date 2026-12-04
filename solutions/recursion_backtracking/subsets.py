"""
Problem: Subsets
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/subsets/

Approach:
- Backtracking with an include or skip choice at every index
- Include nums[i], recurse, then pop to undo the choice
- Skip nums[i] and recurse again
- When i reaches len(nums), store a copy of the current subset

Time Complexity: O(n * 2^n)
Space Complexity: O(n) recursion depth, excluding output
"""

def subsets(nums):
    ans = []

    def solve(i, temp):
        if i == len(nums):
            ans.append(temp.copy())
            return

        temp.append(nums[i])
        solve(i + 1, temp)

        temp.pop()
        solve(i + 1, temp)

    solve(0, [])
    return ans


# Test cases
if __name__ == "__main__":
    print(subsets([1, 2, 3]))
    # Expected: all 8 subsets of [1, 2, 3], including []

    print(subsets([0]))
    # Expected: [[0], []]