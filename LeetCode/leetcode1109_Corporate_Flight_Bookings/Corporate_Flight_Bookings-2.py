from typing import List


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
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        ft = FenwickTree(n + 1)
        
        for first, last, seats in bookings:
            # 변화량 기록
            ft.update(first, seats)
            ft.update(last + 1, -seats) 
        print(ft.tree)

        # 각 항공편의 예약 좌석 수 계산
        return [ft.query(i) for i in range(1, n + 1)]
        

if __name__ == "__main__":
    sol = Solution()

    # Example 1: bookings = [[1,2,10],[2,3,20],[2,5,25]], n = 5
    # Expected: [10, 55, 45, 25, 25]
    print(sol.corpFlightBookings([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5))

    # Example 2: bookings = [[1,2,10],[2,2,15]], n = 2
    # Expected: [10, 25]
    print(sol.corpFlightBookings([[1, 2, 10], [2, 2, 15]], 2))

    # 항공편이 하나뿐인 경우
    # Expected: [7]
    print(sol.corpFlightBookings([[1, 1, 7]], 1))

    # 예약이 없는 항공편이 있는 경우
    # Expected: [0, 5, 5, 0]
    print(sol.corpFlightBookings([[2, 3, 5]], 4))

    # 전체 구간을 여러 번 예약한 경우
    # Expected: [3, 3, 3]
    print(sol.corpFlightBookings([[1, 3, 1], [1, 3, 2]], 3))
