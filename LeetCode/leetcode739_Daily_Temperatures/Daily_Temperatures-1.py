from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stk = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):
            while stk and stk[-1][0] < temperatures[i]:
                _, idx = stk.pop()
                res[idx] = i - idx
            stk.append((temperatures[i], i))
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
