from typing import List
"""
2. Sorting + HashMap

핵심 아이디어:
- 원본 배열의 중복을 유지한 채 오름차순 정렬
- 각 원소가 처음 등장하는 인덱스를 HashMap에 저장
- 처음 등장하는 인덱스는 자신보다 작은 원소의 개수와 동일

TC: O(N log N)
- 배열 정렬: O(N log N)
- HashMap 생성 및 결과 조회: O(N) (평균)

SC: O(N)
- 정렬된 배열과 HashMap 저장
"""

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        # 정렬 + hashmap
        sorted_nums = sorted(nums)
        val_idx = {}
        for idx, val in enumerate(sorted_nums):
            if val not in val_idx:
                val_idx[val] = idx
        return [val_idx[x] for x in nums]


if __name__ == "__main__":
    sol = Solution()

    # Example 1: nums = [8,1,2,2,3]
    # Expected: [4, 0, 1, 1, 3]
    print(sol.smallerNumbersThanCurrent([8, 1, 2, 2, 3]))

    # Example 2: nums = [6,5,4,8]
    # Expected: [2, 1, 0, 3]
    print(sol.smallerNumbersThanCurrent([6, 5, 4, 8]))

    # Example 3: nums = [7,7,7,7]
    # Expected: [0, 0, 0, 0]
    print(sol.smallerNumbersThanCurrent([7, 7, 7, 7]))

    # 최솟값(0)과 최댓값(100)이 포함된 경우
    # Expected: [3, 0, 2, 0]
    print(sol.smallerNumbersThanCurrent([100, 0, 50, 0]))
