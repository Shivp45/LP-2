from collections import defaultdict, deque

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)
        self.vertices = set()  # Track all vertices explicitly

    def add_edge(self, u, v):
        self.graph[u].append(v)
        # Uncomment below line if you want UNDIRECTED graph
        # self.graph[v].append(u)
        self.vertices.add(u)
        self.vertices.add(v)

    def dfs_util(self, v, visited):
        visited[v] = True
        print(v, end=' ')
        for i in self.graph[v]:
            if not visited.get(i, False):   # safer check
                self.dfs_util(i, visited)

    def dfs(self, start):
        visited = {vertex: False for vertex in self.vertices}
        if start not in visited:
            print("Start vertex not found in graph.")
            return
        self.dfs_util(start, visited)
        print()

    def bfs(self, start):
        visited = {vertex: False for vertex in self.vertices}
        if start not in visited:
            print("Start vertex not found in graph.")
            return

        queue = deque([start])   # changed to deque
        visited[start] = True

        while queue:
            v = queue.popleft()   # O(1) operation
            print(v, end=' ')
            for i in self.graph[v]:
                if not visited.get(i, False):   # safer check
                    queue.append(i)
                    visited[i] = True
        print()


def main():
    g = Graph()

    while True:
        print("\n1. Add Edge")
        print("2. Depth First Search (DFS)")
        print("3. Breadth First Search (BFS)")
        print("4. Quit")
        
        choice = input("Enter your choice: ")

        if choice == '1':
            try:
                u = int(input("Enter source vertex: "))
                v = int(input("Enter destination vertex: "))
                g.add_edge(u, v)
            except ValueError:
                print("Invalid input! Please enter integers.")

        elif choice == '2':
            try:
                start = int(input("Enter starting vertex for DFS: "))
                print("DFS traversal:")
                g.dfs(start)
            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == '3':
            try:
                start = int(input("Enter starting vertex for BFS: "))
                print("BFS traversal:")
                g.bfs(start)
            except ValueError:
                print("Invalid input! Please enter an integer.")

        elif choice == '4':
            print("Exiting...")
            break

        else:
            print("Invalid choice! Please choose a valid option.")


if __name__ == "__main__":
    main()