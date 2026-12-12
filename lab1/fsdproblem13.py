<<<<<<< HEAD
def longest_run(nums):
    s=set(nums)
    longest=0
    for num in s:
        if num-1 not in s:
            count=1
            current=num
            while current+1 in s:
                current+=1
                count+=1
            longest=max(longest, count)
    return longest
nums=list(map(int,input("Enter numbers:").split()))
print(longest_run(nums))
=======
def longest_run(nums):
    s=set(nums)
    longest=0
    for num in s:
        if num-1 not in s:
            count=1
            current=num
            while current+1 in s:
                current+=1
                count+=1
            longest=max(longest, count)
    return longest
nums=list(map(int,input("Enter numbers:").split()))
print(longest_run(nums))
>>>>>>> d0542b93a7548d3b43db4e8759f70fc155b51744
