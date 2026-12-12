def group_anagrams(words):
    d={}
    for word in words:
        key=''.join(sorted(word))
        if key not in d:
            d[key]=[]
        d[key].append(word)
    return list(d.values())
words=["eat","tea","tan","ate","nat","bat"]
print(group_anagrams(words))
