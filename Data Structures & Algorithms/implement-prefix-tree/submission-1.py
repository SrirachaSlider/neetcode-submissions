class TrieNode:
    def __init__(self):
        self.children = {}
        self.marked = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for c in word:
            if cur.children.get(c) == None:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.marked = True


    def search(self, word: str) -> bool:
        cur = self.root
        for c in word:
            if cur.children.get(c) == None:
                return False
            cur = cur.children[c]
        return cur.marked

    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for c in prefix:
            if cur.children.get(c) == None:
                return False
            cur = cur.children[c]
        return True
        