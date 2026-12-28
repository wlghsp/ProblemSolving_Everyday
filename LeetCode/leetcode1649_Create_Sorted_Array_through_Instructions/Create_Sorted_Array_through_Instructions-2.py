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
    def update(self, node, start, end, index, val):
        if start == end:
            self.tree[node] += val
            return
        mid = (start + end) // 2
        if index <= mid:
            self.update(node * 2, start, mid, index, val)
        else:
            self.update(node * 2 + 1, mid + 1, end, index, val)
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

class Solution:
    def createSortedArray(self, instructions: List[int]) -> int:
        unique_sorted = sorted(set(instructions))
        coord_map = {val: idx for idx, val in enumerate(unique_sorted)}
        st = SegmentTree([0] * len(unique_sorted))

        cost = 0
        for i in range(len(instructions)):
            rank = coord_map[instructions[i]]
            left = st.query(1, 0, st.n - 1, 0, rank - 1)
            right = st.query(1, 0, st.n - 1, rank + 1, st.n - 1)
            cost += min(left, right)
            st.update(1, 0, st.n - 1, rank, 1)

        return cost % (10**9 + 7)


if __name__ == "__main__":
    sol = Solution()

    # Example 1: instructions = [1,5,6,2]
    # Expected: 1
    print(sol.createSortedArray([1, 5, 6, 2]))

    # Example 2: instructions = [1,2,3,6,5,4]
    # Expected: 3
    print(sol.createSortedArray([1, 2, 3, 6, 5, 4]))

    # Example 3: instructions = [1,3,3,3,2,4,2,1,2]
    # Expected: 4
    print(sol.createSortedArray([1, 3, 3, 3, 2, 4, 2, 1, 2]))

    # 원소가 하나뿐인 경우
    # Expected: 0
    print(sol.createSortedArray([100000]))

    # 모든 원소가 같은 경우
    # Expected: 0
    print(sol.createSortedArray([7, 7, 7, 7]))
