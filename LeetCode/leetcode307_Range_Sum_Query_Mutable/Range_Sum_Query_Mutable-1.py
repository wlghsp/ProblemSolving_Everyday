from typing import List
"""
Fenwick Tree (Binary Indexed Tree, BIT)

N: 원본 배열의 크기

핵심 아이디어:
- 원소 갱신과 누적합 조회를 모두 O(log N)에 처리하는 자료구조
- 내부 배열은 1-based 인덱스를 사용
- 각 노드는 전체 누적합이 아닌 특정 구간의 합을 저장

query(i):
- 1번부터 i번까지의 누적합 반환
- 현재 노드의 구간합을 더하고 lowbit만큼 왼쪽으로 이동
- i -= i & -i

update(i, delta):
- i번째 원소를 포함하는 모든 노드에 변화량(delta)을 반영
- lowbit만큼 오른쪽으로 이동하며 상위 구간 갱신
- i += i & -i
- i == 0 이면 무한 루프가 발생하므로 반드시 1-based 사용

TC:
- 초기화: O(N log N) (update를 N번 호출)
- 원소 갱신: O(log N)
- 누적합 조회: O(log N)
- 구간합 조회: O(log N)

SC: O(N)
- tree 배열 저장
- 각 연산의 추가 공간은 O(1)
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

    def update(self, index: int, val: int) -> None:
        delta = val - self.nums[index]
        self.ft.update(index + 1, delta)
        self.nums[index] = val

    def sumRange(self, left: int, right: int) -> int:
        return self.ft.query(right + 1) - self.ft.query(left)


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
