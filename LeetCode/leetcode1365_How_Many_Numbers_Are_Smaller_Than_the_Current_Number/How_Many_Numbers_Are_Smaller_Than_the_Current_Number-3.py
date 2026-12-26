from typing import List
"""
3. Counting + Prefix Sum

N: 원소의 개수, K: 원소의 값 범위

상태 정의:
- freq[x]: 값이 x인 원소의 등장 횟수
- prefix[x]: 값이 x 미만인 원소의 개수

핵심 아이디어:
- 원소의 등장 횟수를 기록
- 0-based + Padding 방식으로 등장 횟수의 누적합 계산
- prefix[x]를 조회하여 자신보다 작은 원소의 개수 반환

TC: O(N + K)
- 등장 횟수 기록: O(N)
- 누적합 계산: O(K)
- 결과 배열 생성: O(N)

SC: O(K)
- 빈도 배열과 누적합 배열 저장 (반환 배열 제외)

값의 범위가 0~100으로 고정되어 있으므로 
TC: O(N), SC: O(1)로도 표현 가능 
"""

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        freq = [0] * 101

        # 1. 각 원소의 등장 횟수 기록
        for n in nums:
            freq[n] += 1

        # 2. freq 배열을 누적합으로 변환
        prefix = [0] * 102
        for i in range(101):
            prefix[i + 1] = prefix[i] + freq[i]

        # 3. 각 원소보다 작은 원소의 개수 반환
        return [prefix[x] for x in nums]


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
