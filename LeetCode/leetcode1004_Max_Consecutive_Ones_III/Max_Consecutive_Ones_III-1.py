from typing import List


class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        pass


if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
    # Expected: 6
    print(sol.longestOnes([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2))

    # Example 2: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
    # Expected: 10
    print(sol.longestOnes([0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3))

    # 하나도 뒤집을 수 없는 경우
    # Expected: 2
    print(sol.longestOnes([1, 1, 0, 1], 0))

    # 모두 0이고 뒤집을 수 없는 경우
    # Expected: 0
    print(sol.longestOnes([0, 0, 0], 0))

    # 0을 전부 뒤집을 수 있는 경우
    # Expected: 4
    print(sol.longestOnes([0, 1, 0, 1], 2))
