
"""
Problem: Group Anagrams
Platform: LeetCode
Difficulty: Medium
Link: https://leetcode.com/problems/group-anagrams/

Approach:
- Sort the letters of each word.
- Use the sorted word as a dictionary key.
- Store words with the same key in one group.

Time Complexity: O(n * k log k)
Space Complexity: O(n * k)
"""

def groupAnagrams(strs):
    groups = {}

    for word in strs:
        key = "".join(sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())


if __name__ == "__main__":
    print(groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
    # Expected groups: ["eat", "tea", "ate"], ["tan", "nat"], ["bat"]

    print(groupAnagrams([""]))
    # Expected: [[""]]

    print(groupAnagrams(["a"]))
    # Expected: [["a"]]
