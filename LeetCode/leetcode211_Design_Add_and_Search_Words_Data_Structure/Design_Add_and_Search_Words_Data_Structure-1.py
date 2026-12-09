class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        current = self.root

        for char in word:
            # 해당 문자의 자식 노드가 없으면 생성
            if char not in current.children:
                current.children[char] = TrieNode()
            # 자식 노드로 이동
            current = current.children[char]
        # 단어의 끝 표시
        current.is_end = True

    def search(self, word: str) -> bool:

        def dfs(current, index):
            # Base Case: 모든 문자를 탐색한 경우
            # 실제 단어의 끝인지 확인
            if index == len(word):
                return current.is_end

            # 현재 탐색할 문자
            char = word[index]

            # Case 1: 일반 문자
            if char != '.':
                if char not in current.children:
                    return False
                # 해당 자식 노드만 재귀적으로 탐색
                return dfs(current.children[char], index + 1)
            # Case 2: 와일드카드('.')
            else:
                for child in current.children.values():
                    # 하나의 경로라도 성공하면 즉시 반환
                    if dfs(child, index + 1):
                        return True
                # 모든 경로의 탐색이 실패한 경우
                return False
        # 루트 노드와 첫 번째 문자부터 탐색 시작
        return dfs(self.root, 0)

# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
