class TrieNode:
    """Вузол Trie"""
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.value = None


class Trie:
    """Базова реалізація Trie"""
    def __init__(self):
        self.root = TrieNode()

    def put(self, word: str, value=None):
        """Додаємо слово у Trie"""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True
        node.value = value

    def get_all_words(self, node=None, prefix="", words=None):
        """Повертаємо всі слова у Trie"""
        if words is None:
            words = []
        if node is None:
            node = self.root

        if node.is_end_of_word:
            words.append(prefix)

        for char, child_node in node.children.items():
            self.get_all_words(child_node, prefix + char, words)

        return words