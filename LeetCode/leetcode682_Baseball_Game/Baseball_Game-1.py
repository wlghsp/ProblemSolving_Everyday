from typing import List


class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []

        for op in operations:
            if op == 'C':
                record.pop()
            elif op == 'D':
                record.append(record[-1] * 2)
            elif op == '+':
                record.append(record[-1] + record[-2])
            else:
                record.append(int(op))

        return sum(record)



if __name__ == "__main__":
    sol = Solution()

    # Example 1: operations = ["5","2","C","D","+"]
    # Expected: 30
    print(sol.calPoints(["5", "2", "C", "D", "+"]))

    # Example 2: operations = ["5","-2","4","C","D","9","+","+"]
    # Expected: 27
    print(sol.calPoints(["5", "-2", "4", "C", "D", "9", "+", "+"]))

    # Example 3: operations = ["1","C"]
    # Expected: 0
    print(sol.calPoints(["1", "C"]))

    # 음수에 D를 적용하는 경우
    # Expected: -9
    print(sol.calPoints(["-3", "D"]))
