class Solution:
    """
    Leetcode 205: Isomorphic Strings
    """

    def isIsomorphic(self, s: str, t: str) -> bool:
        map_s = {}
        map_t = {}

        for i in range(len(s)):
            if s[i] not in map_s and t[i] not in map_t:
                map_s[s[i]] = t[i]
                map_t[t[i]] = s[i]
            else:
                if (s[i] in map_s and map_s[s[i]] != t[i]) or (
                    t[i] in map_t and map_t[t[i]] != s[i]
                ):
                    return False

        return True


if __name__ == "__main__":
    sol = Solution()
    print(sol.isIsomorphic("paper", "title"))
