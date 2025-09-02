
def dfs(graph,start):
    visited=set()
    stack = [start]
    result=[]

    while stack:
        res=stack.pop()
        if res not in visited:
            visited.add(res)
            result.append(res)

            for neighbour in reversed(graph.get(res,[])):
                stack.append(neighbour)
    return result

graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4],
    3: [1, 5],
    4: [1, 2, 5],
    5: [3, 4]
}
print(dfs(graph,0))

