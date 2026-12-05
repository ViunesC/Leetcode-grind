class Solution:
    """
    Leetcode 49: Group Anagrams
    """

    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # Overall: O(m * n)
        sorted_to_raw = {}

        for str in strs: # O(m)
            chars = [0] * 26

            for s in str: # O(n)
                chars[ord(s) - 97] += 1

            key = tuple(chars)
            li = sorted_to_raw.get(key, [])
            li.append(str)
            sorted_to_raw[key] = li

        results = []
        for v in sorted_to_raw.values(): # O(m)
            results.append(v)

        return results


if __name__ == "__main__":
    sol = Solution()
    # eat tea ate cat
    print(sol.groupAnagrams(["eat","tea", "ate", "cat"]))