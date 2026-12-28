class Solution:
    def isValid(self, s):
        stack = []

        d = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for ch in s:
            if ch in "({[":
                stack.append(ch)

            else:
                if not stack or stack[-1] != d[ch]:
                    return False

                stack.pop()

        return len(stack) == 0