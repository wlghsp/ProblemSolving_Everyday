"""
N: 문자열 s의 길이

TC: O(N)
- O(N): 문자열 순회 및 Stack 처리
- O(N): "".join(stk)

SC: O(N)
- O(N): Stack
"""
class Solution:
    def removeDuplicates(self, s: str) -> str:
        stk = []
        for c in s:
            if stk and stk[-1] == c:
                stk.pop()
            else:
                stk.append(c)
        return "".join(stk)

if __name__ == "__main__":
    sol = Solution()

    # Example 1: s = "abbaca"
    # Expected: "ca"
    print(sol.removeDuplicates("abbaca"))

    # Example 2: s = "azxxzy"
    # Expected: "ay"
    print(sol.removeDuplicates("azxxzy"))

    # 전부 제거되는 경우
    # Expected: ""
    print(repr(sol.removeDuplicates("abba")))

    # 같은 문자가 홀수 개인 경우
    # Expected: "a"
    print(sol.removeDuplicates("aaa"))

    # 한 글자
    # Expected: "a"
    print(sol.removeDuplicates("a"))
