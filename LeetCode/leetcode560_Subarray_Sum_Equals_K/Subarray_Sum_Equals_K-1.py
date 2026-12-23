from collections import defaultdict
from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        prefix_map = defaultdict(int)
        prefix_map[0] = 1

        count = 0
        for right in range(n):
            current = prefix[right + 1]

            # 1. 이전 누적합 중 current - k의 등장 횟수를 count에 추가
            count += prefix_map[current - k]
            # 2. 현재 누적합 current의 등장 횟수 증가
            prefix_map[current] += 1
            
        return count



    # def subarraySum(self, nums: List[int], k: int) -> int:
    #     n = len(nums)
    #     prefix = [0] * (n + 1)
    #     for i in range(n):
    #         prefix[i + 1] = prefix[i] + nums[i]
            
    #     count = 0
    #     for right in range(n):
    #         for left in range(right + 1):
    #             if prefix[right + 1] - prefix[left] == k:
    #                 count += 1
    #     return count


if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [1,1,1], k = 2
    # Expected: 2
    print(sol.subarraySum([1, 1, 1], 2))

    # Example 2: nums = [1,2,3], k = 3
    # Expected: 2
    print(sol.subarraySum([1, 2, 3], 3))

    # 음수가 포함된 경우
    # Expected: 3
    print(sol.subarraySum([1, -1, 0], 0))

    # k가 0이고 모든 원소가 0인 경우
    # Expected: 6
    print(sol.subarraySum([0, 0, 0], 0))

    # 합이 k인 부분 배열이 없는 경우
    # Expected: 0
    print(sol.subarraySum([1], 0))
