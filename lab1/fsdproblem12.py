<<<<<<< HEAD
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
=======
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
>>>>>>> d0542b93a7548d3b43db4e8759f70fc155b51744
