from typing import List

"""
Coordinate Compression (좌표 압축)

핵심 아이디어:
- 중복을 제거하고 오름차순으로 정렬
- 각 고유한 값에 순위를 부여
- 원래 값의 대소 관계와 동일 여부를 유지하면서 값의 범위를 연속적인 인덱스로 변환

TC: O(N log N)
- 중복 제거: O(N)
- 정렬: O(N log N)
- 좌표 매핑 및 변환: O(N)

SC: O(N)
- 고유 원소 배열 및 좌표 매핑 저장

"""

class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        unique_sorted = sorted(set(arr))

        coord_map = {val: idx for idx, val in enumerate(unique_sorted, start=1)}

        return [coord_map[x] for x in arr]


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
