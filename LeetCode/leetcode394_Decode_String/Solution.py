class Solution:
    def decodeString(self, s: str) -> str:
        stk = []

        for c in s:
            if ']' == c:
                char = []
                while stk and stk[-1] != '[':
                    char.append(stk.pop())
                char.reverse()
                stk.pop()

                num = []
                while stk and stk[-1].isdigit():
                    num.append(stk.pop())
                num.reverse()

                for _ in range(int("".join(num))):
                    stk.append("".join(char))
            else:
                stk.append(c)

        return "".join(stk)

if __name__ == "__main__":
    sol = Solution()

    # Example 1: s = "3[a]2[bc]"
    # Expected: "aaabcbc"
    print(sol.decodeString("3[a]2[bc]"))

    # Example 2: s = "3[a2[c]]"
    # Expected: "accaccacc"
    print(sol.decodeString("3[a2[c]]"))

    # Example 3: s = "2[abc]3[cd]ef"
    # Expected: "abcabccdcdcdef"
    print(sol.decodeString("2[abc]3[cd]ef"))

    print(sol.decodeString("100[leetcode]"))
