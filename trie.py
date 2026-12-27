
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    # Insert a word
    def insert(self, word):
        node = self.root

        for char in word.lower():
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end = True

    # Search words using prefix
    def search_prefix(self, prefix):
        node = self.root
        prefix = prefix.lower()

        for char in prefix:
            if char not in node.children:
                return []

            node = node.children[char]

        results = []

        def collect(current, path):
            if current.is_end:
                results.append(path)

            for char, child in current.children.items():
                collect(child, path + char)

        collect(node, prefix)

        return results
