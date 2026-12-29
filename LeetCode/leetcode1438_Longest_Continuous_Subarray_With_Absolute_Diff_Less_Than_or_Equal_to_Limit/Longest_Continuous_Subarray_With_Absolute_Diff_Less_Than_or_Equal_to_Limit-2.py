from typing import List

"""
Sliding Window + Segment Tree (구간 최솟값/최댓값)

핵심 아이디어:
- 조건을 만족하는 구간은 왼쪽 원소를 빼도 만족하므로 right를 되돌리지 않는다.
- left가 움직일 때 필요한 새 최솟값/최댓값을 세그먼트 트리로 구한다.

상태 정의 / 불변식:
- tree[node] = 해당 구간의 (최솟값, 최댓값)
- 안 겹치는 구간은 항등원 (inf, -inf)를 반환한다.
- while이 끝나면 [left, right]는 right에서 끝나는 가장 긴 유효 구간이다.

TC: O(N log N)
- build O(N), left와 right의 이동이 합쳐서 최대 2N번이고 매번 query O(log N)

SC: O(N)
- 트리 4N칸, 재귀 스택 O(log N)
"""
class SegmentTree:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.tree = [0] * (4 * self.n)
        self.build(nums, 1, 0, self.n - 1)
    def build(self, nums, node, start, end):
        if start == end:
            self.tree[node] = (nums[start], nums[start])
            return
        mid = (start + end) // 2
        self.build(nums, node * 2, start, mid)
        self.build(nums, node * 2 + 1, mid + 1, end)
        self.tree[node] = (min(self.tree[node * 2][0], self.tree[node * 2 + 1][0]), max(self.tree[node * 2][1], self.tree[node * 2 + 1][1]))

    def query(self, node, start, end, left, right):
        if right < start or end < left:
            return (float('inf'), float('-inf'))
        if left <= start and end <= right:
            return self.tree[node]
        
        mid = (start + end) // 2
        left_res = self.query(node * 2, start, mid, left, right)
        right_res = self.query(node * 2 + 1, mid + 1, end, left, right)
        return (min(left_res[0], right_res[0]), max(left_res[1], right_res[1])) 

class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        st = SegmentTree(nums)
        left = 0
        max_length = 0
        for right in range(len(nums)):
            # 1. 세그먼트 트리로 현재 구간 조회
            min_val, max_val = st.query(1, 0, st.n - 1, left, right)
            # 2. 조건을 만족할 때까지 윈도우 축소
            while max_val - min_val > limit:
                left += 1
                min_val, max_val = st.query(1, 0, st.n - 1, left, right)

            # 3. 최대 길이 갱신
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
