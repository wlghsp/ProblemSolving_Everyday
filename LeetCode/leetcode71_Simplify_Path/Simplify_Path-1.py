"""
N: path 문자열의 전체 길이
M: 분리된 경로 요소의 개수

TC: O(N)
- O(N): path.split('/')
- O(M): 경로 요소 순회 및 Stack 처리
- O(N): '/'.join(stk)

SC: O(N)
- O(N): split()으로 생성된 문자열 리스트
- O(M): Stack
- O(N): 반환 문자열 생성

"""
class Solution:
    def simplifyPath(self, path: str) -> str:
        paths = path.split('/')
        result = []
        for p in paths:
            if '..' == p:
                if result:
                    result.pop()
            elif p in ['', '.']:
                pass
            else:
                result.append(p)
        return '/' + "/".join(result)

if __name__ == "__main__":
    sol = Solution()

    # Example 1: path = "/home/"
    # Expected: "/home"
    print(sol.simplifyPath("/home/"))

    # Example 2: path = "/home//foo/"
    # Expected: "/home/foo"
    print(sol.simplifyPath("/home//foo/"))

    # Example 3: path = "/home/user/Documents/../Pictures"
    # Expected: "/home/user/Pictures"
    print(sol.simplifyPath("/home/user/Documents/../Pictures"))

    # Example 4: path = "/../"
    # Expected: "/"
    print(sol.simplifyPath("/../"))

    # Example 5: path = "/.../a/../b/c/../d/./"
    # Expected: "/.../b/d"
    print(sol.simplifyPath("/.../a/../b/c/../d/./"))

    # 루트만 있는 경우
    # Expected: "/"
    print(sol.simplifyPath("/"))

    # 점으로 시작하는 이름은 일반 디렉터리
    # Expected: "/.hidden/..a"
    print(sol.simplifyPath("/.hidden/..a"))
