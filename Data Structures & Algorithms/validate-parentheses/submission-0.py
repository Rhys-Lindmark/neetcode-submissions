class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        only_brackets = ''

        for char in s:
            if char not in "()[]{}":
                continue
            only_brackets += char 

        for bracket in only_brackets:
            if bracket in "([{":
                stack.append(bracket)
            else:
                looking_for = ""
                if bracket == ")":
                    looking_for = "("
                elif bracket == "]":
                    looking_for = "["
                elif bracket == "}":
                    looking_for = "{"

                if len(stack) > 0:
                    if stack[-1] == looking_for:
                        stack.pop()
                    else:
                        return False
                else:
                    return False
        if len(stack) == 0:
            return True
        else:
            return False