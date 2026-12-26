from typing import List

"""
1. Brute Force (완전 탐색)

핵심 아이디어:
- 각 원소를 배열의 모든 원소와 비교
- 현재 원소보다 작은 원소의 개수를 계산

TC: O(N^2)
- 각 원소에 대해 N번 비교 수행

SC: O(1)
- 반환 배열을 제외하면 상수 공간만 사용
"""

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        # brute force
        n = len(nums)
        result = [0] * n

        for i in range(n ):
            curr = nums[i]
            cnt = 0
            for j in range(n):
                if curr > nums[j]:
                   cnt += 1
            result[i] = cnt 
        return result


if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [8,1,2,2,3]
    # Expected: [4, 0, 1, 1, 3]
    print(sol.smallerNumbersThanCurrent([8, 1, 2, 2, 3]))

    # Example 2: nums = [6,5,4,8]
    # Expected: [2, 1, 0, 3]
    print(sol.smallerNumbersThanCurrent([6, 5, 4, 8]))

    # Example 3: nums = [7,7,7,7]
    # Expected: [0, 0, 0, 0]
    print(sol.smallerNumbersThanCurrent([7, 7, 7, 7]))

    # 최솟값(0)과 최댓값(100)이 포함된 경우
    # Expected: [3, 0, 2, 0]
    print(sol.smallerNumbersThanCurrent([100, 0, 50, 0]))
