from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for s in strs:
            sorted_s = "".join(sorted(s))
            groups[sorted_s].append(s)
                    
        return list(groups.values())


def normalize(groups):
    # 그룹 순서·그룹 내 순서와 무관하게 비교
    if groups is None:
        return None
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    sol = Solution()

    tests = [
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["", ""], [["", ""]]),
        (["abc", "bca", "cab", "xyz"], [["abc", "bca", "cab"], ["xyz"]]),
        (["ab", "ba", "abc"], [["ab", "ba"], ["abc"]]),
        (["aab", "abb"], [["aab"], ["abb"]]),
    ]

    for i, (strs, expected) in enumerate(tests, 1):
        result = sol.groupAnagrams(strs)
        ok = normalize(result) == normalize(expected)
        print(f"Test {i}: {'PASS' if ok else 'FAIL'} | input={strs} | got={result} | expected={expected}")
