from typing import List
"""
Difference Array 

N: 구간의 개수, K: 최대 좌표 범위

TC: O(N + K)
- 각 구간의 시작과 종료 변화량 기록: O(N)
- 차분 배열의 누적합에서 최댓값 계산: O(K)

SC: O(K)
- 차분 배열 저장
"""

class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        max_end = max(end for _, end in intervals)
        diff = [0] * (max_end + 2)

        for start, end in intervals:
            diff[start] += 1
            diff[end + 1] -= 1

        min_groups = 0
        groups = 0
        for change in diff:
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
