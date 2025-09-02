def survivors(A,B):
    stack=[]
    survivors=0
    for i in range(len(A)):
        fish,direction=A[i],B[i]
        if direction == 1:
            stack.append(fish)

        else:
            while stack:
                if stack[-1]>fish:
                    break
                else:
                    stack.pop()
            if not stack:
                survivors+=1

    return survivors+len(stack)

A = [4, 3, 2, 1, 5]
B = [0, 1, 0, 0, 0]
print(survivors(A,B))

def min_blocks_needed(H):
    stack=[]
    blocks=0

    for i in H:
        print(stack)
        while stack and stack[-1]>i:
            stack.pop()
        if not stack or stack[-1]<i:
            stack.append(i)
            blocks+=1
    return blocks
H = [8, 8, 5, 7, 9, 8, 7, 4, 8]
print(min_blocks_needed(H))


