from typing import List


class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        
        left = 0
        for right in range(len(nums)):
            if right - left > k:
                window.remove(nums[left])
                left += 1
            if nums[right] in window:
                return True
            
            window.add(nums[right])
        return False

if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [1,2,3,1], k = 3
    # Expected: True
    print(sol.containsNearbyDuplicate([1, 2, 3, 1], 3))

    # Example 2: nums = [1,0,1,1], k = 1
    # Expected: True
    print(sol.containsNearbyDuplicate([1, 0, 1, 1], 1))

    # Example 3: nums = [1,2,3,1,2,3], k = 2
    # Expected: False
    print(sol.containsNearbyDuplicate([1, 2, 3, 1, 2, 3], 2))

    # 원소가 하나인 경우
    # Expected: False
    print(sol.containsNearbyDuplicate([1], 1))

    # k = 0인 경우 (서로 다른 두 인덱스가 필요)
    # Expected: False
    print(sol.containsNearbyDuplicate([1, 1], 0))

    # k가 배열 길이보다 큰 경우
    # Expected: True
    print(sol.containsNearbyDuplicate([1, 2, 1], 10))
