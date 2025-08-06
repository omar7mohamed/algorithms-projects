from graphviz import Digraph
import os


def draw_huffman_tree(root):
    try:
        os.environ["PATH"] += os.pathsep + 'C:/Program Files/Graphviz/bin'

        dot = Digraph(comment='Huffman Tree',
                      format='png',
                      graph_attr={'dpi': '300'})

        def add_nodes(node):
            if not node:
                return
            node_id = str(id(node))
            label = f"{node.char} ({node.freq})" if node.char else str(node.freq)
            dot.node(node_id, label=label, shape='circle')

            if node.left:
                add_nodes(node.left)
                dot.edge(node_id, str(id(node.left)), label="0")
            if node.right:
                add_nodes(node.right)
                dot.edge(node_id, str(id(node.right)), label="1")

        add_nodes(root)
        dot.render('huffman_tree', view=True, cleanup=True)
        return True

    except Exception as e:
        print(f"Graphviz Error: {e}")
        return False