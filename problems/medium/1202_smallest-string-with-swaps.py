class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        # Build adjacency list for union-find (graph of connected indices)
        graph = [[] for _ in range(n)]
        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        # DFS to find all connected components (sets of swappable indices)
        visited = [False] * n
        result = list(s)  # mutable copy of s

        for i in range(n):
            if not visited[i]:
                # Find all nodes in this component
                component = []
                stack = [i]
                visited[i] = True
                while stack:
                    node = stack.pop()
                    component.append(node)
                    for neighbor in graph[node]:
                        if not visited[neighbor]:
                            visited[neighbor] = True
                            stack.append(neighbor)

                # Sort the indices in this component
                component.sort()
                # Get the characters at those indices, sort them
                chars = [s[idx] for idx in component]
                chars.sort()
                # Place sorted characters back (smallest at smallest index)
                for pos, char in zip(component, chars):
                    result[pos] = char

        return ''.join(result)