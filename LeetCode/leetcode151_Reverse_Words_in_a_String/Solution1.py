"""
N: 문자열 s의 전체 길이
M: 문장에 포함된 단어의 개수

TC: O(N)
- O(N): 공백 및 단어 탐색
- O(N): 문자열 슬라이싱 전체 비용
- O(M): result.reverse()
- O(N): " ".join(result)

SC: O(N)
- O(M): result 리스트
- O(N): 추출된 문자열 저장
- O(N): 반환 문자열 생성
"""
class Solution:
    def reverseWords(self, s: str) -> str:
        result = []
        i = 0
        n = len(s)
        while i < n:
            # 1. 단어 만나기 전까지 건너뛰기
            while i < n and s[i] == " ":
                i += 1
            
            if i >= n:
                break

            # 2. 문자를 탐색하여 문자 만들기
            start = i
            while i < n and s[i] != " ":
                i += 1
            # 3. 문자를 담기
            result.append(s[start:i])
            
        result.reverse()

        return " ".join(result)

if __name__ == "__main__":
    solution = Solution()

    # Test case 1
    s1 = "the sky is blue"
    result1 = solution.reverseWords(s1)
    print(f"Test 1: '{result1}'")  # Expected: "blue is sky the"

    # Test case 2
    s2 = "  hello world  "
    result2 = solution.reverseWords(s2)
    print(f"Test 2: '{result2}'")  # Expected: "world hello"

    # Test case 3
    s3 = "a good   example"
    result3 = solution.reverseWords(s3)
    print(f"Test 3: '{result3}'")  # Expected: "example good a"

    # Test case 4
    s4 = "  Bob    Loves  Alice   "
    result4 = solution.reverseWords(s4)
    print(f"Test 4: '{result4}'")  # Expected: "Alice Loves Bob"
