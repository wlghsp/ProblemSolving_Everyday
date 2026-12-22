from typing import List
"""
Sweep Line

N: trips의 개수

핵심 아이디어:
- 탑승과 하차를 각각 양수와 음수 이벤트로 표현
- 위치를 기준으로 이벤트 정렬
- 같은 위치에서는 하차 이벤트를 먼저 처리
- 누적 탑승 인원이 capacity를 초과하는지 검사

TC: O(N log N)
- 2N개의 이벤트 생성: O(N)
- 이벤트 정렬: O(N log N)
- 이벤트 순회: O(N)

SC: O(N)
- 이벤트 배열 저장
"""

class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        events = []
        for numP, fr, to in trips:
            events.append((fr, numP))
            events.append((to, -numP))
        events.sort()
        passengers = 0
        for _, change in events:
            passengers += change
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
