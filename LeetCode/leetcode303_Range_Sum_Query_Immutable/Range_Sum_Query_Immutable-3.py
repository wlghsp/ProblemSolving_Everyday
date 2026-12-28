from typing import List

class SegmentTree:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.tree = [0] * (self.n * 4)
        self.build(nums, 1, 0, self.n - 1)

    def build(self, nums, node, start, end):
        if start == end:
            self.tree[node] = nums[start]
            return
        mid = (start + end) // 2
        self.build(nums, node * 2, start, mid) 
        self.build(nums, node * 2 + 1, mid + 1, end) 
        self.tree[node] = self.tree[node * 2] + self.tree[node * 2 + 1]

    def query(self, node, start, end, left, right):
        if right < start or left > end:
            return 0
        if left <= start and end <= right:
            return self.tree[node]

        mid = (start + end) // 2
        left_sum = self.query(node * 2, start, mid, left, right)
        right_sum = self.query(node * 2 + 1, mid + 1, end, left, right)
        return left_sum + right_sum

class NumArray:
    def __init__(self, nums: List[int]):
        self.st = SegmentTree(nums)

    def sumRange(self, left: int, right: int) -> int:
        return self.st.query(1, 0, self.st.n - 1, left, right)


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
