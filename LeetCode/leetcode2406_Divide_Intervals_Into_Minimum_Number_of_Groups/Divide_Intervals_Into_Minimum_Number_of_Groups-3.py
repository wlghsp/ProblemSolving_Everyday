from typing import List


class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        pass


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

    # 먼저 끝난 그룹을 재사용하는 경우
    # Expected: 2
    print(sol.minGroups([[1, 10], [2, 3], [4, 5], [6, 7]]))
