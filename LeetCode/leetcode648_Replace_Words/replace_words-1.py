"""
N: sentence 전체 문자열의 길이
M: dictionary의 단어 개수
K: dictionary의 최대 단어 길이

TC: O(MK + N)
- O(MK): Trie 생성
- O(N): sentence.split()
- O(N): 전체 단어 탐색
- O(N): 결과 문자열 join()

SC: O(MK + N)
- O(MK): Trie 노드 및 자식 딕셔너리 
- O(N): 분리된 단어 및 결과 저장
- O(K): search() 내부 임시 리스트
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word) -> None:
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.is_end = True

    def search(self, word) -> str:
        current = self.root
        result = []
        for char in word:
            if char not in current.children:
                return word
            
            result.append(char)
            current = current.children[char]

            if current.is_end:
                break
            
        return "".join(result)

class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        trie = Trie()
        for word in dictionary:
            trie.insert(word)
        result = []
        for word in sentence.split():
            replace_word = trie.search(word)
            result.append(replace_word)
        return " ".join(result)
