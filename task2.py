from trie import Trie


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:

        if not isinstance(pattern, str):
            raise TypeError("❌ Аргумент 'pattern' має бути рядком.")
        if not pattern:
            raise ValueError("❌ Аргумент 'pattern' не може бути порожнім.")

        # Отримуємо всі слова з Trie
        all_words = self.get_all_words()

        # Підраховуємо кількість слів, що закінчуються заданим суфіксом
        count = sum(1 for word in all_words if word.endswith(pattern))
        return count

    def has_prefix(self, prefix) -> bool:
       
        if not isinstance(prefix, str):
            raise TypeError("❌ Аргумент 'prefix' має бути рядком.")
        if not prefix:
            raise ValueError("❌ Аргумент 'prefix' не може бути порожнім.")

        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


if __name__ == "__main__":
    # -------------------------------------------------
    # Тестування реалізації
    # -------------------------------------------------
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    print("🔹 Усі слова в Trie:", trie.get_all_words())

    # Тестування count_words_with_suffix
    print("\n🔸 Перевірка count_words_with_suffix:")
    tests_suffix = {
        "e": 1,     # apple
        "ion": 1,   # application
        "a": 1,     # banana
        "at": 1,    # cat
        "z": 0      # немає
    }

    for pattern, expected in tests_suffix.items():
        result = trie.count_words_with_suffix(pattern)
        print(f"Суфікс '{pattern}': знайдено {result} (очікувалося {expected})")
        assert result == expected

    # Тестування has_prefix
    print("\n🔸 Перевірка has_prefix:")
    tests_prefix = {
        "app": True,   # apple, application
        "bat": False,  # немає
        "ban": True,   # banana
        "ca": True,    # cat
        "dog": False   # немає
    }

    for prefix, expected in tests_prefix.items():
        result = trie.has_prefix(prefix)
        print(f"Префікс '{prefix}': {result} (очікувалося {expected})")
        assert result == expected

    print("\n✅ Усі тести пройдено успішно!")