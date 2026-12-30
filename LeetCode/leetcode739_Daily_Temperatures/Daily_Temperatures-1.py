from typing import List

"""
Monotonic Stack (Next Greater Element)

핵심 아이디어:
- 아직 더 따뜻한 날을 못 찾은 날들의 인덱스를 스택에 둔다.
- 오늘보다 추운 날을 꺼내면서 그 날의 답을 확정한다.

불변식:
- 스택에는 답이 정해지지 않은 날만 있고, 온도는 뒤로 갈수록 높아지지 않는다. 

TC: O(N)
- 각 인덱스는 한 번 들어가고 최대 한 번 나온다. (분할 상환)

SC: O(N)
- 온도가 계속 높아지지 않으면 스택에 N개가 남는다. (반환 배열 제외)
"""

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stk = []
        res = [0] * len(temperatures)
        for curr in range(len(temperatures)):
            while stk and temperatures[stk[-1]] < temperatures[curr]:
                prev = stk.pop()
                res[prev] = curr - prev
            stk.append(curr)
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
