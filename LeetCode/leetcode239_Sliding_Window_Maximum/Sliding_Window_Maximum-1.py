from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        left = 0
        max_deque = deque()

        for right in range(len(nums)):
            while max_deque and nums[max_deque[-1]] < nums[right]:
                max_deque.pop()

            max_deque.append(right)

            if right - left + 1 < k:
                continue
            
            while max_deque and max_deque[0] < left:
                max_deque.popleft()
            res.append(nums[max_deque[0]])
            left += 1

        return res



if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [1,3,-1,-3,5,3,6,7], k = 3
    # Expected: [3, 3, 5, 5, 6, 7]
    print(sol.maxSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3))

    # Example 2: nums = [1], k = 1
    # Expected: [1]
    print(sol.maxSlidingWindow([1], 1))

    # 계속 감소하는 경우
    # Expected: [5, 4, 3]
    print(sol.maxSlidingWindow([5, 4, 3, 2, 1], 3))

    # 같은 값이 반복되는 경우
    # Expected: [4, 4, 4]
    print(sol.maxSlidingWindow([4, 4, 2, 4], 2))

    # k가 배열 길이와 같고 모두 음수인 경우
    # Expected: [-1]
    print(sol.maxSlidingWindow([-7, -1, -3], 3))
