<<<<<<< HEAD
def isBalanced(s):
    stack=[]
    pairs={')':'(','}':'{',']':'['}
    for ch in s:
        if ch in '({[':
            stack.append(ch)
        elif ch in ')}]':
            if not stack or stack[-1]!=pairs[ch]:
                return False
            stack.pop()
    return len(stack)==0
s = input("Enter brackets: ")
if isBalanced(s):
    print("Balanced")
else:
    print("Not Balanced")
=======
def isBalanced(s):
    stack=[]
    pairs={')':'(','}':'{',']':'['}
    for ch in s:
        if ch in '({[':
            stack.append(ch)
        elif ch in ')}]':
            if not stack or stack[-1]!=pairs[ch]:
                return False
            stack.pop()
    return len(stack)==0
s = input("Enter brackets: ")
if isBalanced(s):
    print("Balanced")
else:
    print("Not Balanced")
>>>>>>> d0542b93a7548d3b43db4e8759f70fc155b51744
