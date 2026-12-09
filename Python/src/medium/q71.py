from collections import deque


class Solution:
    """
    Leetcode 71: Simplify Path
    """

    def simplifyPath(self, path: str) -> str:
        stack = deque()

        segment = []

        for chr in path:
            # trim all extra heading slashes
            if chr == "/":
                if not segment:
                    continue
                else:
                    seg_str = "".join(segment)

                    # if segment == ".."
                    if seg_str == "..":
                        if stack:
                            stack.pop()
                    elif seg_str != ".":
                        stack.append(seg_str)
                    # if segment == "."
                    segment.clear()
            else:
                # until hitting next slash
                # collect segment
                segment.append(chr)

        if segment:
            seg_str = "".join(segment)
            if seg_str == "..":
                if stack:
                    stack.pop()
            elif seg_str != ".":
                stack.append("".join(seg_str))
        
        
        return "/" + "/".join(stack)