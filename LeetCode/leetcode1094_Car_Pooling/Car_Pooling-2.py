from typing import List
"""
Difference Array (이모스법)

N: trips의 개수, K: 전체 좌표 범위

- 탑승 위치에 +numP, 하차 위치에 -numP 기록
- 차분 배열의 누적합을 통해 현재 탑승 인원 계산
- 정원을 초과하면 즉시 False 반환

TC: O(N + K)
- 차분 기록: O(N)
- 누적합 계산: O(K)

SC: O(K)
- 차분 배열 저장
"""

class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        diff = [0] * 1001
        for numP, fr, to in trips:
            diff[fr] += numP
            diff[to] -= numP

        passengers = 0
        for i in range(1001):
            passengers += diff[i]
            if passengers > capacity:
                return False
        return True



if __name__ == "__main__":
    sol = Solution()

    # Example 1: trips = [[2,1,5],[3,3,7]], capacity = 4
    # Expected: False
    print(sol.carPooling([[2, 1, 5], [3, 3, 7]], 4))

    # Example 2: trips = [[2,1,5],[3,3,7]], capacity = 5
    # Expected: True
    print(sol.carPooling([[2, 1, 5], [3, 3, 7]], 5))

    # 하차 지점과 다음 승차 지점이 같은 경우
    # Expected: True
    print(sol.carPooling([[2, 1, 5], [3, 5, 7]], 3))

    # 한 번의 trip이 이미 정원을 초과하는 경우
    # Expected: False
    print(sol.carPooling([[5, 0, 3]], 4))

    # 입력이 승차 지점 순으로 정렬되지 않은 경우
    # Expected: False
    print(sol.carPooling([[3, 5, 9], [2, 1, 6], [1, 0, 2]], 4))


    # 위치가 최댓값(1000)인 경우
    # Expected: True
    print(sol.carPooling([[4, 0, 1000]], 4))
