from typing import List
"""
Coordinate Compression + Fenwick Tree

N: 전체 원소의 개수, U: 고유한 원소의 개수

핵심 아이디어:
- 좌표 압축을 통해 원소의 대소 관계를 유지하면서 순위 부여
- Fenwick Tree에 이미 삽입된 원소의 등장 횟수를 저장
- query(rank - 1): 현재 값보다 작은 원소의 개수
- i - query(rank): 현재 값보다 큰 원소의 개수
- 두 개수 중 최솟값을 삽입 비용으로 누적
- 비용 계산 후 현재 원소의 등장 횟수를 증가

불변식:
- 인덱스 i를 처리하기 직전 Fenwick Tree에는 
  instructions[:i]에 속한 원소들의 등장 횟수가 저장되어 있다. 

TC: O(N log N)
- 중복 제거: O(N)
- 고유 원소 정렬: O(U log U)
- 좌표 매핑: O(U)
- N번의 조회 및 갱신: O(N log U)

SC: O(U)
- 고유 원소 배열, 좌표 매핑, Fenwick Tree 저장
- 최악의 경우 U = N이므로 O(N)
"""

class FenwickTree:
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)
    def update(self, i: int, delta: int) -> None:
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
    def createSortedArray(self, instructions: List[int]) -> int:
        unique_sorted = sorted(set(instructions))
        coord_map = {val: idx for idx, val in enumerate(unique_sorted, start=1)}
        ft = FenwickTree(len(unique_sorted))

        cost = 0
        for i in range(len(instructions)):
            rank = coord_map[instructions[i]]
            left, right = ft.query(rank - 1), i - ft.query(rank)
            cost += min(left, right)
            ft.update(rank, 1)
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
