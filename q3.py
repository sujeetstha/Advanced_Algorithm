import matplotlib.pyplot as plt
import networkx as nx

# Tree Node Definition 
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# DP Solution 
def min_service_centers(root):
    """
    Returns the minimum number of service centers needed to cover all nodes.
    """    
    
    def dfs(node):
        if not node:
            # Null nodes are considered covered (state 1), no center needed
            return (0, 0, float('inf'))
        
        left = dfs(node.left)
        right = dfs(node.right)

        # State 2: Place a service center here
        place_center = 1 + min(left) + min(right)

        # State 1: Node is covered, no center here
        covered = min(
            place_center,
            left[2] + min(right[1:]),
            right[2] + min(left[1:])
        )

        # State 0: Node needs coverage
        needs_center = left[1] + right[1]

        return (needs_center, covered, place_center)

    res = dfs(root)
    # Minimum centers needed: node is either covered or has a center
    return min(res[1], res[2])


#  Helper Function to Build Tree
def build_tree(nodes):
    """
    Builds binary tree from list with None as nulls (level-order insertion)
    """
    if not nodes:
        return None
    root = TreeNode(nodes[0])
    queue = [root]
    i = 1
    while i < len(nodes):
        current = queue.pop(0)
        if current:
            if i < len(nodes) and nodes[i] is not None:
                current.left = TreeNode(nodes[i])
            queue.append(current.left)
            i += 1
            if i < len(nodes) and nodes[i] is not None:
                current.right = TreeNode(nodes[i])
            queue.append(current.right)
            i += 1
    return root


# Visualization 
def plot_tree(root, service_centers=None):
    """
    Visualizes the binary tree using networkx.
    Nodes with service centers are marked red.
    """
    G = nx.DiGraph()
    labels = {}

    def add_edges(node, parent=None):
        if not node:
            return
        labels[id(node)] = str(node.val)
        if parent:
            G.add_edge(id(parent), id(node))
        add_edges(node.left, node)
        add_edges(node.right, node)

    add_edges(root)

    pos = nx.spring_layout(G)
    plt.figure(figsize=(8, 6))
    
    node_colors = []
    def color_nodes(node):
        if not node:
            return
        node_colors.append('red' if service_centers and node in service_centers else 'lightblue')
        color_nodes(node.left)
        color_nodes(node.right)

    color_nodes(root)
    nx.draw(G, pos, with_labels=True, labels=labels, node_size=1200, node_color=node_colors, font_size=10)
    plt.title("Binary Tree with Service Centers (Red Nodes)")
    plt.show()


# Main Program 
def main():
    print("=== Minimum Service Centers in a Binary Tree ===")
    
    # Example input
    nodes = [0,0,None,0,None,0,None,None,0]
    root = build_tree(nodes)
    
    min_centers = min_service_centers(root)
    print("Minimum number of service centers required:", min_centers)

    
    plot_tree(root)


if __name__ == "__main__":
    main()
