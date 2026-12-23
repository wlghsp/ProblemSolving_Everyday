from typing import List
"""
1. Prefix Sum (0-based + Padding)

상태 정의:
- prefix[i]: 처음 i개 원소의 누적합

핵심 아이디어:
- left_sum = prefix[i]
- right_sum = total - left_sum - nums[i]
- 현재 원소를 제외한 왼쪽과 오른쪽의 구간합 비교

TC: O(N)
- 누적합 배열 생성 및 Pivot Index 탐색

SC: O(N)
- 누적합 배열 저장
"""

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        n = len(nums) 
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = nums[i] + prefix[i]

        total = prefix[n]

        for i in range(n):
            left_sum = prefix[i]
            right_sum = total - left_sum - nums[i]
            if left_sum == right_sum:
                return i
        return -1


if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [1,7,3,6,5,6]
    # Expected: 3
    print(sol.pivotIndex([1, 7, 3, 6, 5, 6]))

    # Example 2: nums = [1,2,3]
    # Expected: -1
    print(sol.pivotIndex([1, 2, 3]))

    # Example 3: nums = [2,1,-1]
    # Expected: 0
    print(sol.pivotIndex([2, 1, -1]))

    # 마지막 인덱스가 pivot인 경우
    # Expected: 2
    print(sol.pivotIndex([1, -1, 5]))

    # 원소가 하나뿐인 경우
    # Expected: 0
    print(sol.pivotIndex([5]))

    # pivot이 여러 개면 가장 왼쪽을 반환하는 경우
    # Expected: 0
    print(sol.pivotIndex([0, 0, 0]))
