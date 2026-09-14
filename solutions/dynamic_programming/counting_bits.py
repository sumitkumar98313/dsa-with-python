"""
Problem: Counting Bits
Platform: LeetCode
Difficulty: Easy
Link: https://leetcode.com/problems/counting-bits/

Approach:
- dp[i] = dp[i // 2] + (i % 2)
- i // 2 removes the last bit
- i % 2 checks if the last bit is 1

Time Complexity: O(n)
Space Complexity: O(n)
"""

def countBits(n):
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i // 2] + (i % 2)
    return dp


# Test cases
if __name__ == "__main__":
    print(countBits(2))   # Expected: [0, 1, 1]
    print(countBits(5))   # Expected: [0, 1, 1, 2, 1, 2]