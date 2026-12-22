from typing import List
"""
Sweep Line

N: 구간의 개수

핵심 아이디어:
- 동시에 겹치는 구간의 최대 개수가 필요한 최소 그룹 개수
- 닫힌 구간 [start, end]를 반개구간 [start, end + 1)로 변환
- 이벤트를 정렬하고 변화량의 누적합에서 최댓값 계산

TC: O(N log N)
- 이벤트 생성: O(N)
- 이벤트 정렬: O(N log N)
- 이벤트 순회: O(N)

SC: O(N)
- 2N개의 이벤트 저장

"""

class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        events = []
        for start, end in intervals:
            events.append((start, 1))
            events.append((end + 1, -1))

        events.sort()

        min_groups = 0
        groups = 0
        for _, change in events:
            groups += change
            min_groups = max(min_groups, groups)
        return min_groups

if __name__ == "__main__":
    sol = Solution()

    # Example 1: intervals = [[5,10],[6,8],[1,5],[2,3],[1,10]]
    # Expected: 3
    print(sol.minGroups([[5, 10], [6, 8], [1, 5], [2, 3], [1, 10]]))

    # Example 2: intervals = [[1,3],[5,6],[8,10],[11,13]]
    # Expected: 1
    print(sol.minGroups([[1, 3], [5, 6], [8, 10], [11, 13]]))

    # 끝점과 시작점이 같은 경우
    # Expected: 2
    print(sol.minGroups([[1, 5], [5, 8]]))

    # 길이가 1인 같은 구간이 여러 개인 경우
    # Expected: 3
    print(sol.minGroups([[1, 1], [1, 1], [1, 1]]))

    # 위치가 최댓값(1000000)인 경우
    # Expected: 2
    print(sol.minGroups([[1, 1000000], [1000000, 1000000]]))
