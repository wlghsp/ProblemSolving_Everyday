from typing import List
"""
N: 원본 배열의 길이
U: 중복을 제거한 원소의 개수

Segment Tree + Coordinate Compression

불변식:
- 리프 노드는 압축된 값의 등장 횟수를 저장
- 내부 노드는 담당 구간의 등장 횟수 값을 저장

TC: O(N log N) (U >= 2인 경우)
- 좌표 압축: O(N + U log U), 평균 기준
- 트리 생성: O(U)
- 빈도수 갱신: O(N log U)
- 구간합 조회: O(N log U)

SC: O(U) (결과 배열 제외)
- 좌표 압축 및 세그먼트 트리: O(U)
- 재귀 호출 스택: O(log U)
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
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        unique_sorted = sorted(set(nums))
        coord_map = {val: idx for idx, val in enumerate(unique_sorted)}

        st = SegmentTree([0] * len(unique_sorted))
        for x in nums:
            st.update(1, 0, st.n - 1, coord_map[x], 1)
        return [st.query(1, 0, st.n - 1, 0, coord_map[x] - 1) for x in nums]
        
if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [8,1,2,2,3]
    # Expected: [4, 0, 1, 1, 3]
    print(sol.smallerNumbersThanCurrent([8, 1, 2, 2, 3]))

    # Example 2: nums = [6,5,4,8]
    # Expected: [2, 1, 0, 3]
    print(sol.smallerNumbersThanCurrent([6, 5, 4, 8]))

    # Example 3: nums = [7,7,7,7]
    # Expected: [0, 0, 0, 0]
    print(sol.smallerNumbersThanCurrent([7, 7, 7, 7]))

    # 최솟값(0)과 최댓값(100)이 포함된 경우
    # Expected: [3, 0, 2, 0]
    print(sol.smallerNumbersThanCurrent([100, 0, 50, 0]))
