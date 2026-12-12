"""
N: chars 배열의 길이

TC: O(N)
- O(N) : 연속된 문자 탐색
- O(N): 압축 결과 기록
SC: O(log N)
- O(1): 인덱스 및 상태 변수
- O(log N): str(length) 임시 문자열
"""

class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        read = 0
        write = 0

        while read < n:
            curr = chars[read]
            j = read
            # 1. 연속된 동일 문자 탐색
            while j < n and chars[j] == curr:
                j += 1
            length = j - read

            # 2. 압축할 문자 기록 
            chars[write] = curr
            write += 1

            # 3. 문자가 2개 이상이면 개수 기록
            if length > 1:
                for num in str(length): 
                    chars[write] = num
                    write += 1

            read = j
        return write 
