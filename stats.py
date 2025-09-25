def get_num_words(text):
    words = text.split()
    return len(words)
def get_num_characters(text):
    ltext = text.lower()
    counts = {}
    for char in ltext:
        counts[char] = counts.get(char, 0) + 1
    return counts
def get_sorted(text):
    ltext = text.lower()
    counts = {}
    for char in ltext:
        counts[char] = counts.get(char, 0) + 1
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    for char, counts in sorted_counts:
        print(f"{char}: {counts}")
    