"""
N: products의 상품 개수
K: 상품 이름의 최대 길이
L: searchWord의 길이

TC: O(NK log N + NK + L)
- O(NK log N): products.sort()
- O(NK): Trie 생성
- O(L): search()

SC: O(NK + L)
- O(NK): Trie 노드 
- O(NK): 노드별 suggestions
- O(L): 검색 결과

"""
class TrieNode:
    def __init__(self):
        self.children = {}
        self.suggestions = []
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
            if len(current.suggestions) < 3:
                current.suggestions.append(word)

    def search(self, word: str) -> list[list[str]]:
        current = self.root
        result = []
        failed = False

        for char in word:
            if failed or char not in current.children:
                failed = True
                result.append([])
                continue

            current = current.children[char]

            result.append(current.suggestions)


        return result
        

class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        products.sort()
        trie = Trie()
        for product in products:
            trie.insert(product)
            
        return trie.search(searchWord)
