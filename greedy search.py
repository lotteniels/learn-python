import heapq


# Example graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# Heuristic values (estimated distance to goal F)
heuristic = {
    'A': 4,
    'B': 3,
    'C': 2,
    'D': 5,
    'E': 1,
    'F': 0
}


def best_first_search(graph, heuristic, start, goal):
    priority_queue = []
    heapq.heappush(priority_queue, (heuristic[start], start))
    visited = set()

    while priority_queue:
        _, node = heapq.heappop(priority_queue)

        print("Visiting:", node)

        if node == goal:
            print("Goal found:", node)
            return True

        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                heapq.heappush(priority_queue, (heuristic[neighbor], neighbor))
    print("Goal not found")
    return False


best_first_search(graph, heuristic, 'A', 'F')
