from typing import List

"""
N: 항공편의 개수, Q: 예약의 개수

핵심 아이디어:
- diff[i]: 이전 항공편 대비 현재 항공편의 예약 좌석 수 변화량
- 구간 내부를 직접 갱신하지 않고 시작점과 종료점에만 변화량 기록
- 닫힌 구간 [first, last]이므로 last + 1에서 증가량을 상쇄
- 차분배열의 누적합을 계산하여 실제 예약 좌석 수 복원

초기 조건:
- 항공편 번호가 1부터 시작하고 last + 1에 접근하므로 N + 2 크기의 배열을 생성

TC: O(Q + N)
- 각 예약의 변화량 기록: O(Q)
- 누적합 계산 및 결과 반환: O(N)

SC: O(N)
- 차분 배열

"""
class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        diff = [0] * (n + 2)
        for first, last, seats in bookings:
            diff[first] += seats
            diff[last + 1] -= seats
        passengers = 0
        for i in range(1, n  + 1):
            passengers += diff[i]
            diff[i] = passengers
        return diff[1:n+1]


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
