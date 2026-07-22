def longestValidParentheses(s: str) -> int:
    # Initialize stack with -1 to serve as a base index for boundary calculation
    stack = [-1]
    max_len = 0

    for i, char in enumerate(s):
        if char == "(":
            # Push the index of '(' onto the stack
            stack.append(i)
        else:
            # Pop the matching '(' or previous boundary
            stack.pop()

            if not stack:
                # If stack is empty, this ')' has no match.
                # Push current index to act as the new boundary.
                stack.append(i)
            else:
                # Calculate the valid length: current index minus top index of stack
                max_len = max(max_len, i - stack[-1])

    return max_len
