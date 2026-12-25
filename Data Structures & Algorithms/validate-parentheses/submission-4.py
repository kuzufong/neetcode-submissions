class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching_open = {')': '(', '}': '{', ']': '['}
        for char in s:
            if char in matching_open:
                if not stack or stack.pop() != matching_open[char]:
                    return False
            else:
                stack.append(char)

        return not stack
                           
            