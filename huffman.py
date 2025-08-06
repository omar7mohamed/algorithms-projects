import heapq
from collections import defaultdict


class HuffmanNode:
    def __init__(self, char=None, freq=0, left=None, right=None):
        self.char = char
        self.freq = freq
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


class HuffmanCoding:
    def __init__(self):
        self.codes = {}
        self.reverse_mapping = {}
        self.frequencies = defaultdict(int)
        self.tree_root = None

    def encode(self, text):
        if not text:
            return "", None

        self.__init__()
        for char in text:
            self.frequencies[char] += 1

        heap = [HuffmanNode(char=c, freq=f) for c, f in self.frequencies.items()]
        heapq.heapify(heap)

        while len(heap) > 1:
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            merged = HuffmanNode(freq=left.freq + right.freq, left=left, right=right)
            heapq.heappush(heap, merged)

        self.tree_root = heap[0]

        def traverse(node, code=""):
            if node.char:
                self.codes[node.char] = code
                self.reverse_mapping[code] = node.char
                return
            traverse(node.left, code + "0")
            traverse(node.right, code + "1")

        traverse(self.tree_root)
        return ''.join([self.codes[char] for char in text]), self.tree_root

    def decode(self, encoded_text):
        current = self.tree_root
        decoded = []
        for bit in encoded_text:
            current = current.left if bit == '0' else current.right
            if current.char:
                decoded.append(current.char)
                current = self.tree_root
        return ''.join(decoded)