from typing import List
"""
4. Coordinate Compression + Fenwick Tree

N: 원소의 개수, U: 고유한 원소의 개수

핵심 아이디어:
- 좌표 압축을 통해 원소의 대소 관계를 유지하면서
  고유한 값을 1부터 U까지의 연속된 인덱스로 변환
- Fenwick Tree에 원소의 값이 아닌 등장 횟수를 저장
- 각 원소의 압축 좌표에 등장 횟수 1을 누적

상태 정의:
- coord_map[x]: 원소 x의 압축 좌표(순위)
- update(rank, 1): 해당 순위의 등장 횟수 증가
- query(rank): 해당 순위 이하인 원소의 개수

결과 계산:
- query(coord_map[x] - 1)을 통해 x보다 작은 원소의 개수 조회
- rank - 1을 사용하여 자신과 동일한 값을 가진 원소는 제외

TC: O(N log N)
- 중복 제거: O(N)
- 고유 원소 정렬: O(U log U)
- 좌표 매핑: O(U)
- 등장 횟수 갱신: O(N log U)
- 작은 원소의 개수 조회: O(N log U)

SC: O(U)
- 고유 원소 배열, 좌표 매핑, Fenwick Tree 저장
- 최악의 경우 U = N이므로 O(N)
- 반환 배열은 제외

Counting + Prefix Sum과의 차이:
- Prefix Sum은 정적인 등장 횟수의 누적합을 관리
- Fenwick Tree는 동적인 등장 횟수 갱신과 조회를 지원
- 이번 문제에서는 Counting + Prefix Sum이 더 효율적이지만,
  동적인 빈도 관리와 좌표 압축의 결합을 학습하기 위한 풀이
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
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        unique_sorted = sorted(set(nums))
        coord_map = {val: idx for idx, val in enumerate(unique_sorted, start=1)}

        ft = FenwickTree(len(unique_sorted))
        for x in nums:
            ft.update(coord_map[x], 1)
        return [ft.query(coord_map[x] - 1) for x in nums]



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
