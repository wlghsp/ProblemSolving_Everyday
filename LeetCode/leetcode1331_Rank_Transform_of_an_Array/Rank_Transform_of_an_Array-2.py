from bisect import bisect_left
from typing import List
"""
2. Coordinate Compression + Binary Search

핵심 아이디어:
- 중복을 제거하고 오름차순으로 정렬
- bisect_left를 통해 각 원소의 정렬된 위치 탐색
- 0-based 인덱스에 1을 더하여 순위 반환

TC: O(N log N)
- 중복 제거: O(N)
- 고유 원소 정렬: O(N log N)
- 각 원소의 순위 탐색: O(N log N)

SC: O(N)
- 정렬된 고유 원소 배열 저장
"""

class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        unique_sorted = sorted(set(arr))

        return [bisect_left(unique_sorted, x) + 1 for x in arr]


if __name__ == "__main__":
    sol = Solution()

    # Example 1: arr = [40,10,20,30]
    # Expected: [4, 1, 2, 3]
    print(sol.arrayRankTransform([40, 10, 20, 30]))

    # Example 2: arr = [100,100,100]
    # Expected: [1, 1, 1]
    print(sol.arrayRankTransform([100, 100, 100]))

    # Example 3: arr = [37,12,28,9,100,56,80,5,12]
    # Expected: [5, 3, 4, 2, 8, 6, 7, 1, 3]
    print(sol.arrayRankTransform([37, 12, 28, 9, 100, 56, 80, 5, 12]))

    # 빈 배열인 경우
    # Expected: []
    print(sol.arrayRankTransform([]))

    # 음수와 큰 값이 섞인 경우
    # Expected: [3, 1, 2, 1]
    print(sol.arrayRankTransform([1000000000, -1000000000, 0, -1000000000]))
