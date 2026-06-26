from collections import Counter

def frequentWords(text, k):
    words = text.split()
    count = Counter(words)

    ans = []
    seen = set()

    for word in words:
        if word not in seen and count[word] >= k:
            ans.append(word)
            seen.add(word)

    return ans

text = "a mouse is smaller than a dog but a dog is stronger"
k = 2
print(frequentWords(text, k))