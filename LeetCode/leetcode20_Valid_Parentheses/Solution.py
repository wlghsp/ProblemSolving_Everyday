class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {')':'(', '}':'{', ']':'['}

        stk = []
        for c in s:
            if c in parentheses:
                if not stk or parentheses[c] != stk[-1]:
                    return False
                
                stk.pop()
            else:
                stk.append(c)

        return len(stk) == 0
