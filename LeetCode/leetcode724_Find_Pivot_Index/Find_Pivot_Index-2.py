from typing import List


class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        for i in range(n):
            right_sum = total - left_sum - nums[i]
            if left_sum == right_sum:
                return i
            
            left_sum += nums[i]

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
