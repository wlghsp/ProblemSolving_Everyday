from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        pass


if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [8,2,4,7], limit = 4
    # Expected: 2
    print(sol.longestSubarray([8, 2, 4, 7], 4))

    # Example 2: nums = [10,1,2,4,7,2], limit = 5
    # Expected: 4
    print(sol.longestSubarray([10, 1, 2, 4, 7, 2], 5))

    # Example 3: nums = [4,2,2,2,4,4,2,2], limit = 0
    # Expected: 3
    print(sol.longestSubarray([4, 2, 2, 2, 4, 4, 2, 2], 0))

    # 원소가 하나뿐인 경우
    # Expected: 1
    print(sol.longestSubarray([1000000000], 0))

    # 전체 배열이 조건을 만족하는 경우
    # Expected: 5
    print(sol.longestSubarray([1, 5, 3, 2, 4], 4))
