from typing import List

"""
N: 전체 원소의 개수, U: 고유한 원소의 개수

핵심 아이디어:
- 좌표 압축으로 원소의 대소 관계를 유지하면서 순위 부여
- Fenwick Tree에 원소의 등장 횟수를 저장
- 오른쪽 원소들의 빈도만 관리하기 위해 역방향 순회
- query(rank - 1)로 현재 원소보다 작은 원소의 갯수 조회
- 조회 후 update(rank, 1)로 현재 원소의 등장 횟수 증가

불변식:
- 인덱스 i를 처리하기 직전 Fenwick Tree에는 
  nums[i + 1:]에 속한 원소들의 등장 횟수만 저장되어 있다.

TC: O(N log N)
- 중복 제거: O(N)
- 고유 원소 정렬: O(U log U)
- 좌표 매핑: O(U)
- N번의 조회 및 갱신: O(N log U)

SC: O(U)
- 고유 원소 배열, 좌표 매핑, Fenwick Tree 저장
- 최악의 경우 U = N이므로 O(N)
- 반환 배열 제외

주의 사항:
- list.insert(0, x)는 O(N)이므로 반복 사용 시 O(N^2)
- 결과 배열을 미리 생성하고 원본 인덱스에 직접 기록
"""

class FenwickTree:
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)
    def update(self, i: int, delta: int):
        while i <= self.n:
            self.tree[i] += delta
            i += i & -i
    def query(self, i: int) -> int:
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total
    
class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        unique_sorted = sorted(set(nums))
        coord_map = {val: idx for idx, val in enumerate(unique_sorted,  start=1)}

        ft = FenwickTree(len(unique_sorted))
        res = [0] * len(nums)
        for i in range(len(nums) - 1, -1, -1):
            rank = coord_map[nums[i]]
            res[i] = ft.query(rank - 1)
            ft.update(rank, 1)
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
