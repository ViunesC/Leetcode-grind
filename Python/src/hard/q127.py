import string


class Solution:
    """
    Leetcode 127: Word Ladder
    """

    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        words = set(wordList)

        if endWord not in words:
            return 0

        # bidirectional BFS
        beginSet = {beginWord}
        endSet = {endWord}

        visited = set()
        nextSet = set()
        step = 1

        while beginSet and endSet:
            if len(beginSet) > len(endSet): # trace the side with less candidate for efficiency
                beginSet, endSet = endSet, beginSet

            nextSet.clear()

            for cand in beginSet:
                for i in range(len(cand)):
                    for c in string.ascii_lowercase:
                        if c == cand[i]:
                            continue
                        
                        new_cand = cand[:i] + c + cand[i+1:]

                        if new_cand in endSet:
                            return step + 1
                        if new_cand in words and new_cand not in visited:
                            nextSet.add(new_cand)
                            visited.add(new_cand)

            beginSet = nextSet.copy()
            step += 1

        return 0



    

if __name__ == "__main__":
    sol = Solution()
    print(sol.ladderLength("hit", "cog", ["hot","dot","dog","lot","log","cog"]))