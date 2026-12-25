from typing import List

"""
3. Sorting + Index Tracking (정렬 + 인덱스 추적)

핵심 아이디어:
- (값, 원래 인덱스)로 묶어 정렬하여 원본 위치를 보존
- 정렬 후 같은 값은 인접하므로 바로 앞의 값과만 비교
- 값이 달라질 때만 순위를 증가시키고 원래 인덱스에 기록

불변식:
- rank는 지금까지 확인한 고유 원소의 개수

TC: O(N log N)
- 튜플 생성: O(N)
- 정렬: O(N log N)
- 순위 기록: O(N)

SC: O(N)
- (값, 인덱스) 튜플 배열 저장
- 반환 배열 O(N)은 별도
"""

class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        if not arr:
            return []
        
        pairs = [(val, idx) for idx, val in enumerate(arr)]
        pairs.sort()
        
        result = [0] * len(arr)
        rank = 1
        prev = pairs[0][0]

        for val, idx in pairs:
            if prev != val:
                rank += 1
                prev = val
            result[idx] = rank

        return result
        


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
