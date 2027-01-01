from typing import List

"""
dp[i][j]: 인덱스 i에서 끝나며, 최대 j개의 0을 1로 변경했을 때의 연속된 1의 최대 길이.
- dp[i][0]: 변경하지 않은 경우
- dp[i][1]: 최대 한 번 변경한 경우

"""
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [[0, 0] for _ in range(n)]

        # 1. 초기 상태 설정
        dp[0][0] = nums[0]
        dp[0][1] = 1
        
        # 2. 점화식에 따라 상태 전이
        for i in range(1, n):
            if nums[i] == 1:
                dp[i][0] = dp[i - 1][0] + 1
                dp[i][1] = dp[i - 1][1] + 1
            else: # 0 인 경우
                dp[i][0] = 0
                dp[i][1] = dp[i - 1][0] + 1
        
        # 3. 최대 길이 반환
        return max(dp[i][1] for i in range(n))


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
