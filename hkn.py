def isBalanced(s):
    stack = []

    for ch in s:
        if ch in ('(', '{'):
            stack.append(ch)
        elif ch == ')':
            if not stack or stack.pop() != '(':
                return "false"
        elif ch == '}':
            if not stack or stack.pop() != '{':
                return "false"

    return "true" if not stack else "false"