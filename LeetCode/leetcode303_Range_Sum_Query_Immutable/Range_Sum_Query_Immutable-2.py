from typing import List


"""
303. Range Sum Query - Immutable
Fenwick Tree (Binary Indexed Tree, BIT) 풀이

N: 원본 배열의 크기

핵심 아이디어:
- Fenwick Tree를 이용하여 누적합을 관리
- tree[i]는 i에서 끝나는 길이 lowbit(i)의 구간합을 저장
- lowbit(i) = i & -i
- 원본 배열은 0-based, Fenwick Tree는 1-based 인덱스 사용

초기화:
- 각 원소의 값을 update(i + 1, num)을 통해 트리에 반영

구간합 조회:
- query(i): 1번부터 i번까지의 누적합
- sumRange(left, right) = query(right + 1) - query(left)

TC:
- 초기화: O(N log N)
- 구간합 조회: O(log N)

SC: O(N)
- Fenwick Tree 배열 저장

기존 Prefix Sum 풀이와의 차이:
- Prefix Sum은 구간합 조회에 O(1), 원소 갱신에 O(N)
- Fenwick Tree는 구간합 조회와 원소 갱신 모두 O(log N)
- 이 문제는 원소 갱신이 없으므로 Prefix Sum이 더 효율적
- Fenwick Tree의 재사용 및 동작 원리 학습을 위한 풀이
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


class NumArray:
    def __init__(self, nums: List[int]):
        self.nums = nums.copy()
        self.ft = FenwickTree(len(nums))
        for i, num in enumerate(nums):
            self.ft.update(i + 1, num)

    def sumRange(self, left: int, right: int) -> int:
        return self.ft.query(right + 1) - self.ft.query(left)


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
