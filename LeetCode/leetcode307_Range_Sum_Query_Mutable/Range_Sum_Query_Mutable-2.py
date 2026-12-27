from typing import List

class SegmentTree:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        self._build(nums, 1, 0, self.n - 1)

    def _build(self, nums, node, start, end):
        if start == end:
            # 리프 노드의 값 저장
            self.tree[node] = nums[start]
            return
        mid = (start + end) // 2
        self._build(nums, 2 * node, start, mid)
        self._build(nums, 2 * node + 1, mid + 1, end)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def query(self, left, right):
        return self._query(1, 0, self.n - 1, left, right)
        
    def _query(self, node, start, end, left, right):
        # 1. 겹치지 않음: 합에 영향이 없는 0 반환
        if right < start or end < left:
            return 0
        
        # 2. 완전히 포함됨: 저장된 구간합을 그대로 사용
        if left <= start and end <= right:
            return self.tree[node]
        
        # 3. 일부만 겹침: 양쪽 자식에게 나눠서 질문
        mid = (start + end) // 2
        left_sum = self._query(2 * node, start, mid, left, right)
        right_sum = self._query(2 * node + 1, mid + 1, end, left, right)
        return left_sum + right_sum

    def update(self,index, val):
        self._update(1, 0, self.n - 1, index, val)
        
    def _update(self, node, start, end, index, val):
        # 1. 리프 도착: 실제 값을 교체
        if start == end:
            self.tree[node] = val
            return
        
        # 2. index가 속한 쪽 자식으로만 내려감
        mid = (start + end) // 2
        if index <= mid:
            self._update(2 * node, start, mid, index, val)
        else:
            self._update(2 * node + 1, mid + 1, end, index, val)
        
        # 3. 돌아오면서 부모의 합을 다시 계산
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1] 

class NumArray:
    def __init__(self, nums: List[int]):
        self.st = SegmentTree(nums)

    def update(self, index: int, val: int) -> None:
        self.st.update(index, val)

    def sumRange(self, left: int, right: int) -> int:
        return self.st.query(left, right)


if __name__ == "__main__":
    # Example 1: nums = [1,3,5]
    num_array = NumArray([1, 3, 5])

    # sumRange(0, 2)
    # Expected: 9
    print(num_array.sumRange(0, 2))

    # update(1, 2) -> nums = [1,2,5]
    # sumRange(0, 2)
    # Expected: 8
    num_array.update(1, 2)
    print(num_array.sumRange(0, 2))

    # 같은 인덱스를 다시 수정하는 경우: update(1, 10) -> nums = [1,10,5]
    # Expected: 15
    num_array.update(1, 10)
    print(num_array.sumRange(1, 2))

    # 원소가 하나뿐이고 음수로 수정하는 경우
    # Expected: -4
    single = NumArray([7])
    single.update(0, -4)
    print(single.sumRange(0, 0))

    # 크기 8에서 첫 원소와 마지막 원소를 수정하는 경우
    # nums = [10,2,3,4,5,6,7,0]
    arr = NumArray([1, 2, 3, 4, 5, 6, 7, 8])
    arr.update(0, 10)
    arr.update(7, 0)

    # Expected: 37
    print(arr.sumRange(0, 7))

    # Expected: 22
    print(arr.sumRange(3, 6))
