from typing import List
"""
Prefix Sum (0-based + Padding)

상태 정의:
- prefix[i]: 처음 i개 원소의 누적합
- prefix[0] = 0 (빈 구간의 합)

점화식:
- prefix[i + 1] = prefix[i] + nums[i]

구간합:
- sumRange(left, right) = prefix[right + 1] - prefix[left]
- 패딩을 통해 left == 0인 경우에도 별도의 경계 처리 불필요

TC:
- 초기화: O(N)
- 구간합 조회: O(1)

SC: O(N)
"""
class NumArray:
    def __init__(self, nums: List[int]):
        n = len(nums)
        self.prefix = [0] * (n + 1)
        for i in range(n):
            self.prefix[i + 1] = nums[i] + self.prefix[i]
        
    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]


if __name__ == "__main__":
    # Example 1: nums = [-2,0,3,-5,2,-1]
    num_array = NumArray([-2, 0, 3, -5, 2, -1])

    # sumRange(0, 2)
    # Expected: 1
    print(num_array.sumRange(0, 2))

    # sumRange(2, 5)
    # Expected: -1
    print(num_array.sumRange(2, 5))

    # sumRange(0, 5)
    # Expected: -3
    print(num_array.sumRange(0, 5))

    # left와 right가 같은 경우
    # Expected: -5
    print(num_array.sumRange(3, 3))

    # 원소가 하나뿐인 경우
    # Expected: 7
    single = NumArray([7])
    print(single.sumRange(0, 0))
