"""
N: 문자열 s의 길이

TC : O(N)
SC: O(1)
"""
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i = len(s) - 1
        # 1. 뒤에서부터 문자를 만날때까지 이동 (skip)
        while i >= 0 and s[i] == " ":
            i -= 1

        # 2. 빈칸을 만나기 전까지 이동 (scan)
        j = i
        while j >= 0 and s[j] != " ":
            j -= 1

        # 3. 단어 길이 반환
        return i - j
