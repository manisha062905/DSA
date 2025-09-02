graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 4],
    3: [1, 5],
    4: [1, 2, 5],
    5: [3, 4]
}
# 0->1->3->5->4->2


from collections import deque
def bfs(adj_list,start):
    visited = set()
    queue = deque([start])
    result =[]

    while queue:
        node=queue.popleft()
        if node not in visited:
            visited.add(node)
            result.append(node)

            for  neighbour in adj_list.get(node,[]):
                if neighbour not in visited:
                    queue.append(neighbour)
    return result

print(bfs(graph, 0))

