"""
N: 저장된 서로 다른 key의 개수
K: 저장된 key의 최대 길이
L: insert에 전달된 key의 길이
P: sum에 전달된 prefix의 길이

insert()
- TC: O(L)
- SC: O(L) # 호출당 추가 공간

sum()
- TC: O(P)
- SC: O(1) # 호출당 추가 공간

전체 자료구조의 공간 복잡도
- O(NK): Trie
- O(N): dictionary

"""
class TrieNode:
    def __init__(self):
        self.children = {}
        self.score = 0

class MapSum:

    def __init__(self):
        self.root = TrieNode()
        self.dictionary = {}

    def insert(self, key: str, val: int) -> None:
        old_val = self.dictionary.get(key, 0)
        delta = val - old_val

        self.dictionary[key] = val
        current = self.root

        for char in key:
            # 1. 자식 노드가 없으면 생성
            if char not in current.children:
                current.children[char] = TrieNode()
            # 2. 자식 노드로 이동
            current = current.children[char]
            # 3. 현재 노드의 score 갱신
            current.score += delta

    def sum(self, prefix: str) -> int:
        current = self.root

        for char in prefix:
            if char not in current.children:
                return 0
            current = current.children[char]
        
        return current.score

# Your MapSum object will be instantiated and called as such:
# obj = MapSum()
# obj.insert(key,val)
# param_2 = obj.sum(prefix)
