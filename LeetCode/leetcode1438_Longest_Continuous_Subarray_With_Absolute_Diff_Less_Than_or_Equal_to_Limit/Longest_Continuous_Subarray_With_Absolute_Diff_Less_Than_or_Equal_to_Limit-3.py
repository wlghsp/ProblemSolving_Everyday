import heapq
from typing import List
"""
Sliding Window + Two Heaps(Lazy Deletion)

N: 배열의 길이

핵심 아이디어:
- Min Heap과 Max Heap을 사용하여 구간의 최댓값과 최솟값을 관리
- 각 힙에 값과 인덱스를 함께 저장
- Max Heap은 값의 부호를 반전해서 구현
- 최댓값과 최솟값의 차이가 limit를 초과하면 윈도우 축소
- 윈도우를 벗어난 원소는 힙의 루트에 도달했을 때 삭제 (Lazy Deletion)

불변식:
- 각 힙의 루트는 현재 윈도우에 속하는 유효한 원소
- Min Heap의 루트는 현재 윈도우의 최솟값
- Max Heap의 루트는 현재 윈도우의 최댓값 (부호 반전 후)
- 윈도우 축소가 끝나면 max_val - min_val <= limit

TC: O(N log N)
- 각 원소는 각 힙에 한 번 삽입되고 최대 한 번 삭제
- 힙 삽입 및 삭제: O(log N)
- 힙의 루트 조회: O(1)
- left와 right는 각각 최대 N번 이동
- 분할 상환 분석을 적용하면 전체 O(N log N)

SC: O(N)
- Min Heap과 Max Heap: 각각 O(N)
- Lazy Deletion으로 인해 윈도우 밖의 원소도 남아 있을 수 있음
- 나머지 변수: O(1)
"""
class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        max_length = 0
        left = 0
        max_heap = []
        min_heap = []
        
        for right in range(len(nums)):
            heapq.heappush(min_heap, (nums[right], right))
            heapq.heappush(max_heap, (-nums[right], right))
            max_val = -max_heap[0][0]
            min_val = min_heap[0][0]
            
            while max_val - min_val > limit:
                left += 1

                # 1. min_heap의 유효하지 않은 루트 삭제
                while min_heap[0][1] < left:
                    heapq.heappop(min_heap)
                # 2. max_heap의 유효하지 않은 루트 삭제
                while max_heap[0][1] < left:
                    heapq.heappop(max_heap)

                # 3. 최솟값과 최댓값 다시 조회
                max_val = -max_heap[0][0]
                min_val = min_heap[0][0]
        
            max_length = max(max_length, right - left + 1)
        return max_length

if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [8,2,4,7], limit = 4
    # Expected: 2
    print(sol.longestSubarray([8, 2, 4, 7], 4))

    # Example 2: nums = [10,1,2,4,7,2], limit = 5
    # Expected: 4
    print(sol.longestSubarray([10, 1, 2, 4, 7, 2], 5))

    # Example 3: nums = [4,2,2,2,4,4,2,2], limit = 0
    # Expected: 3
    print(sol.longestSubarray([4, 2, 2, 2, 4, 4, 2, 2], 0))

    # 원소가 하나뿐인 경우
    # Expected: 1
    print(sol.longestSubarray([1000000000], 0))

    # 전체 배열이 조건을 만족하는 경우
    # Expected: 5
    print(sol.longestSubarray([1, 5, 3, 2, 4], 4))
