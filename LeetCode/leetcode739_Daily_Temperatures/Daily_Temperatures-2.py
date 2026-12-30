from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] * n
        
        for i in range(n - 2, -1, -1):
            j = i + 1
            while temperatures[j] <= temperatures[i]:
                if res[j] == 0:
                    break
                j += res[j]
            
            # 3. 정답 저장
            if temperatures[j] > temperatures[i]:
                res[i] = j - i
        
        return res


if __name__ == "__main__":
    sol = Solution()

    # Example 1: temperatures = [73,74,75,71,69,72,76,73]
    # Expected: [1, 1, 4, 2, 1, 1, 0, 0]
    print(sol.dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]))

    # Example 2: temperatures = [30,40,50,60]
    # Expected: [1, 1, 1, 0]
    print(sol.dailyTemperatures([30, 40, 50, 60]))

    # Example 3: temperatures = [30,60,90]
    # Expected: [1, 1, 0]
    print(sol.dailyTemperatures([30, 60, 90]))

    # 계속 추워지는 경우
    # Expected: [0, 0, 0]
    print(sol.dailyTemperatures([90, 60, 30]))

    # 같은 온도가 이어지는 경우 (같은 온도는 더 따뜻한 날이 아님)
    # Expected: [2, 1, 0]
    print(sol.dailyTemperatures([70, 70, 71]))
