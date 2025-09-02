def longestCommonPrefix(s):
    sorted_data = sorted(s,key=len)
    print(sorted_data)
    check = sorted_data[0]
    prefix=[]
    i=0
    for data in sorted_data[1:]:
        if check[i] == data[i]:
            prefix.append(check[i])
        i=i+1
    print(prefix)
    return prefix

print(longestCommonPrefix(["geeksforgeeks", "geeks", "geek", "geezer"]))