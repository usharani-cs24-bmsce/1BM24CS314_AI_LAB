
# Alpha-Beta Pruning Algorithm

tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [3, 5],
    'E': [6, 9],
    'F': [1, 2],
    'G': [0, -1]
}

pruned = []

def alpha_beta(node, alpha, beta, maximizing):
    # Leaf node
    if isinstance(node, int):
        print("Leaf Value:", node)
        return node

    if maximizing:
        value = float('-inf')
        print("\nMAX Node:", node)

        for child in tree[node]:
            result = alpha_beta(child, alpha, beta, False)
            value = max(value, result)
            alpha = max(alpha, value)

            print("Alpha:", alpha, "Beta:", beta)

            if alpha >= beta:
                remaining = tree[node][tree[node].index(child)+1:]
                for r in remaining:
                    pruned.append((node, r))
                print("PRUNED:", remaining)
                break

        return value

    else:
        value = float('inf')
        print("\nMIN Node:", node)

        for child in tree[node]:
            result = alpha_beta(child, alpha, beta, True)
            value = min(value, result)
            beta = min(beta, value)

            print("Alpha:", alpha, "Beta:", beta)

            if beta <= alpha:
                remaining = tree[node][tree[node].index(child)+1:]
                for r in remaining:
                    pruned.append((node, r))
                print("PRUNED:", remaining)
                break

        return value


# Start Alpha-Beta Search
print("ALPHA-BETA PRUNING")

root_value = alpha_beta('A', float('-inf'),
                        float('inf'), True)

print("\nRoot Node Value:", root_value)
print("Pruned Paths:", pruned)
print("Optimal Path: A -> B -> D -> 5")
