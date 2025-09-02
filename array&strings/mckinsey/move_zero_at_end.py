def move_zero_at_end(arr):
    non_zero = [num for num in arr if num!=0]
    zero_count = len(arr)-len(non_zero)
    return non_zero+[0]*zero_count

print(move_zero_at_end([0,1,1,1,0,1,0,0]))
