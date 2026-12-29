from collections import deque
from typing import List


class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        min_deque = deque()
        max_deque = deque()

        left = 0
        max_length = 0

        for right in range(len(nums)):
            # 1. min_deque의 단조 증가 순서 유지
            while min_deque and nums[min_deque[-1]] > nums[right]:
                min_deque.pop()
            # 2. max_deque의 단조 감소 순서 유지
            while max_deque and nums[max_deque[-1]] < nums[right]:
                max_deque.pop()

            # 3. 새로운 원소 삽입
            min_deque.append(right)
            max_deque.append(right)

            min_val = nums[min_deque[0]]
            max_val = nums[max_deque[0]]

            while max_val - min_val > limit:
                left += 1

                while min_deque and min_deque[0] < left:
                    min_deque.popleft()
                while max_deque and max_deque[0] < left:
                    max_deque.popleft()

                min_val = nums[min_deque[0]]
                max_val = nums[max_deque[0]]

            max_length = max(max_length, right - left + 1)

        return max_length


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
