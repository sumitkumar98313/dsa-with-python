"""
Problem: Merge Intervals
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/merge-intervals/

Approach:
- First sort the intervals by their starting value.
- Store the merged intervals in a result list.
- If the current interval does not overlap with the last interval,
  add it to the result.
- If they overlap, merge them by taking the maximum ending value.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

def merge(intervals):
    intervals.sort()

    result = []

    for interval in intervals:
        if not result or result[-1][1] < interval[0]:
            result.append(interval)
        else:
            result[-1][1] = max(result[-1][1], interval[1])

    return result


# Test cases
if __name__ == "__main__":
    print(merge([[1, 3], [2, 6], [8, 10], [15, 18]]))
    # Expected: [[1, 6], [8, 10], [15, 18]]

    print(merge([[1, 4], [4, 5]]))
    # Expected: [[1, 5]]