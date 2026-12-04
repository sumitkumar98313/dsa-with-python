"""
Problem: Permutations
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/permutations/

Approach:
- Backtracking: build a permutation one number at a time
- Skip any number already in the current path
- When the path length equals len(nums), store a copy
- Pop the last number to undo the choice and try the next one

Time Complexity: O(n * n!)
Space Complexity: O(n) recursion depth, excluding output
"""

def permute(nums):
    ans = []

    def solve(temp):
        if len(temp) == len(nums):
            ans.append(temp.copy())
            return

        for num in nums:
            if num not in temp:
                temp.append(num)
                solve(temp)
                temp.pop()

    solve([])
    return ans


# Test cases
if __name__ == "__main__":
    print(permute([1, 2, 3]))
    # Expected: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

    print(permute([0, 1]))
    # Expected: [[0,1],[1,0]]

    print(permute([1]))
    # Expected: [[1]]