from typing import List

"""
2. Segment Tree (재귀)

핵심 아이디어:
- 노드 하나가 구간 하나의 합을 저장하고, 부모는 두 자식의 합
- query: 안 겹침 -> 0, 완전히 포함 -> 저장된 값, 일부 겹침 -> 양쪽 자식
- update: index가 속한 한쪽으로만 내려가고, 돌아오면 부모를 재계산

불변식:
- tree[node] = node가 담당하는 구간 [start, end]의 합

TC:
- build: O(N), 노드 2N - 1개를 한 번씩 방문
- query / update: O(log N), 트리의 높이가 O(log N)

SC: O(N)
- tree 배열 4N, 재귀 호출 스택 O(log N)

기존 풀이(Fenwick Tree)와의 차이:
- 누적합을 빼지 않고 구간 조각을 합치므로 최댓값, 최솟값에도 적용 가능
- 이전 값을 따로 저장할 필요 없음

"""

class SegmentTree:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        self.build(nums, 1, 0, self.n - 1)

    def build(self, nums, node, start, end):
        if start == end:
            # 리프 노드의 값 저장
            self.tree[node] = nums[start]
            return
        mid = (start + end) // 2
        self.build(nums, 2 * node, start, mid)
        self.build(nums, 2 * node + 1, mid + 1, end)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def query(self, node, start, end, left, right):
        # 1. 겹치지 않음: 합에 영향이 없는 0 반환
        if right < start or end < left:
            return 0
        
        # 2. 완전히 포함됨: 저장된 구간합을 그대로 사용
        if left <= start and end <= right:
            return self.tree[node]
        
        # 3. 일부만 겹침: 양쪽 자식에게 나눠서 질문
        mid = (start + end) // 2
        left_sum = self.query(2 * node, start, mid, left, right)
        right_sum = self.query(2 * node + 1, mid + 1, end, left, right)
        return left_sum + right_sum

    def update(self, node, start, end, index, val):
        # 1. 리프 도착: 실제 값을 교체
        if start == end:
            self.tree[node] = val
            return
        
        # 2. index가 속한 쪽 자식으로만 내려감
        mid = (start + end) // 2
        if index <= mid:
            self.update(2 * node, start, mid, index, val)
        else:
            self.update(2 * node + 1, mid + 1, end, index, val)
        
        # 3. 돌아오면서 부모의 합을 다시 계산
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1] 

class NumArray:
    def __init__(self, nums: List[int]):
        self.st = SegmentTree(nums)

    def update(self, index: int, val: int) -> None:
        self.st.update(1, 0, self.st.n - 1, index, val)

    def sumRange(self, left: int, right: int) -> int:
        return self.st.query(1, 0, self.st.n - 1, left, right)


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
