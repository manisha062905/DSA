
# You have a list of strings (say, words).

# You have a list of queries (say, queries).

# For each query, you count how many words start with that query.
# Example
# words = ["apple", "app", "application", "banana", "band", "bandana"]
# queries = ["app", "ban", "bat", "a"]

# print(prefix_counts(words, queries))
# # Output: [3, 3, 0, 3]

def prefix_counts(words,queries):
    result=[]
    for query in queries:
        count=sum(word.startswith(query) for word in words)
        result.append(count)
    return result

# def prefix_counts(words,queries):
#     output=[]
#     for query  in queries:
#         count=0
#         for word in words:
#             res=word.startswith(query)
#             if res:
#                 count+=1
#         output.append(count)
#     return output


words = ["apple", "app", "application", "banana", "band", "bandana"]
queries = ["app", "ban", "bat", "a"]

print(prefix_counts(words, queries))
