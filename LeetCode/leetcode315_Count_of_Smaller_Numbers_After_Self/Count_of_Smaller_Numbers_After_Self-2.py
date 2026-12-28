from typing import List
"""
Segment Tree + Coordinate Compression

N: 원본 배열의 길이
U: 중복을 제거한 원소의 개수

핵심 아이디어:
- 좌표 압축을 통해 원소의 대소관계를 인덱스로 표현
- 역방향 순회하며 오른쪽 원소들의 등장 횟수를 관리
- [0, rank - 1] 구간합으로 자신보다 작은 원소의 개수 조회

불변식:
- 현재 인덱스 i를 처리하기 직전,
  세그먼트 트리는 nums[i + 1:]의 등장 횟수를 저장

TC: O(N log(U + 1))
- 좌표 압축: O(N + U log U), 평균 기준
- 트리 생성: O(U)
- 조회 및 갱신: 각각 N번 수행

SC: O(N + U) = O(N)
- 좌표 압축 및 트리 배열: O(U)
- 재귀 호출 스택: O(log U)
- 결과 배열: O(N)
"""
class SegmentTree:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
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
        if right < start or end < left:
            return 0
        if left <= start and end <= right:
            return self.tree[node]
        mid = (start + end) // 2
        left_sum = self.query(node * 2, start, mid, left, right)
        right_sum = self.query(node * 2 + 1, mid + 1, end, left, right)
        return left_sum + right_sum

 
class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        unique_sorted = sorted(set(nums))
        coord_map = {val: idx for idx, val in enumerate(unique_sorted)}

        st = SegmentTree([0] * len(unique_sorted))
        res = [0] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            rank = coord_map[nums[i]]

            # 1. 자신보다 작은 원소의 개수 조회
            res[i] = st.query(1, 0, st.n - 1, 0, rank - 1)

            # 2. 현재 원소의 등장 횟수 갯신
            st.update(1, 0, st.n - 1, rank, 1)
        return res

if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [5,2,6,1]
    # Expected: [2, 1, 1, 0]
    print(sol.countSmaller([5, 2, 6, 1]))

    # Example 2: nums = [-1]
    # Expected: [0]
    print(sol.countSmaller([-1]))

    # Example 3: nums = [-1,-1]
    # Expected: [0, 0]
    print(sol.countSmaller([-1, -1]))

    # 내림차순인 경우
    # Expected: [3, 2, 1, 0]
    print(sol.countSmaller([4, 3, 2, 1]))

    # 최솟값, 최댓값, 중복이 섞인 경우
    # Expected: [3, 0, 1, 0]
    print(sol.countSmaller([10000, -10000, 0, -10000]))
