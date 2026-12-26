class Trie:
    """
    Leetcode 208: Implement Trie (Prefix Tree)
    """

    def __init__(self):
        # dictionary of dictionaries
        self.root = {}

    def insert(self, word: str) -> None:
        curr = self.root

        for c in word:
            if c not in curr:
                curr[c] = {}
            curr = curr[c] # construct next char mapping

        curr["_EOW_"] = {} # indicate the end of a word

    def search(self, word: str) -> bool:
        curr = self.root

        for c in word:
            if c not in curr:
                return False
            curr = curr[c]

        return "_EOW_" in curr # check if c is the last charater
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root

        for c in prefix:
            if c not in curr:
                return False
            curr = curr[c]

        return True


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)