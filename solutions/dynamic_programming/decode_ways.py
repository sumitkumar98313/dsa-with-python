"""
Problem: Decode Ways
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/decode-ways/

Approach:
- dp[i] = number of ways to decode s[:i]
- Check single digit s[i-1]: if >= 1, add dp[i-1]
- Check two digit s[i-2:i]: if between 10-26, add dp[i-2]
- Base case: dp[0] = 1, dp[1] = 1 (if s[0] != 0)

Time Complexity: O(n)
Space Complexity: O(n)
"""

def numDecodings(s):
    n = len(s)

    if s[0] == "0":
        return 0

    dp = [0] * (n + 1)
    dp[0] = 1
    dp[1] = 1

    for i in range(2, n + 1):
        oneDigit = int(s[i - 1])
        twoDigit = int(s[i - 2:i])

        if oneDigit >= 1:
            dp[i] += dp[i - 1]

        if 10 <= twoDigit <= 26:
            dp[i] += dp[i - 2]

    return dp[n]


# Test cases
if __name__ == "__main__":
    print(numDecodings("12"))    # Expected: 2
    print(numDecodings("226"))   # Expected: 3
    print(numDecodings("06"))    # Expected: 0