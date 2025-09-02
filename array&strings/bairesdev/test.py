
'''"Write a function to reverse a string."

"Count the number of vowels in a sentence."

"Find the first unique character in a string."

"Check if two strings are anagrams."'''

def reverse_string(S):
    return S[::-1]

def vowels(S):
    vow=['a','e','i','o','u']
    count=0
    for char in S.lower():
        if char in vow:
            count+=1
    return count

def first_unique_char(S):
    data={}
    for char in S:
        if char not in data:
            data[char] = 1
        else:
            data[char]+=1
    for key,value in S:
        if value ==1:
            return key


