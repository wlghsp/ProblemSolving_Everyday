from typing import List

"""
Sliding Window + Counting

N: 배열의 길이

핵심 아이디어:
- right를 이동하며 윈도우 확장
- 윈도우 내 0의 개수를 관리
- 0의 개수가 1을 초과하면 left를 이동하여 윈도우 축소
- 유효한 윈도우의 최대 길이를 갱신

불변식 (윈도우 축소 완료 후):
- zeroes는 현재 윈도우에 포함된 0의 개수
- zeroes <= 1
- 현재 윈도우는 right에서 끝나는 가장 긴 유효 구간

TC: O(N)
- left와 right는 각각 최대 N번 이동
- 각 원소는 최대 한 번 윈도우에 포함되고 한 번 제외

SC: O(1)
- 상수 개의 변수만 사용
"""

class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_len = 0
        zeroes = 0
        left = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                zeroes += 1
            
            while zeroes == 2:
                if nums[left] == 0:
                    zeroes -= 1

                left += 1
            max_len = max(max_len, right - left + 1)
        return max_len


if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [1,0,1,1,0]
    # Expected: 4
    print(sol.findMaxConsecutiveOnes([1, 0, 1, 1, 0]))

    # Example 2: nums = [1,0,1,1,0,1]
    # Expected: 4
    print(sol.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]))

    # 모두 1인 경우
    # Expected: 3
    print(sol.findMaxConsecutiveOnes([1, 1, 1]))

    # 모두 0인 경우
    # Expected: 1
    print(sol.findMaxConsecutiveOnes([0, 0, 0]))
