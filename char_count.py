from collections import Counter

statement = input("Enter a statement: ")
character_counts = Counter(statement)

for character, count in character_counts.items():
    print(f"{character!r}: {count}")
