class Solution:
    """
    Leetcode 290: Word Pattern
    """

    def wordPattern(self, pattern: str, s: str) -> bool:
        p2s, s2p = {}, {}

        s_list = s.strip().split(" ")

        i, j = 0, 0
        while i < len(pattern) and j < len(s_list):
            if pattern[i] not in p2s and s_list[j] not in s2p:
                p2s[pattern[i]] = s_list[j]
                s2p[s_list[j]] = pattern[i]
            else:
                if (pattern[i] in p2s and p2s[pattern[i]] != s_list[j]) or (
                    s_list[j] in s2p and s2p[s_list[j]] != pattern[i]
                ):
                    return False
            i += 1
            j += 1

        if i < len(pattern) or j < len(s_list):
            # not enough mapping
            return False

        return True