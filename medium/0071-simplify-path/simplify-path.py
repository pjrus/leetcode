from collections import deque

class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = deque()
        for file in path.strip("/").split("/"):
            if file == ".." and len(stack) != 0:
                stack.pop()
            if file != "" and file != "." and file != "..":
                stack.append(file)
        return "/" + "/".join(stack)
