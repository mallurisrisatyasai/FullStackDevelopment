<<<<<<< HEAD
def to_roman(n):
    numbers=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
    letters=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
    result=""
    for i in range(len(numbers)):
        while n>=numbers[i]:
            result+=letters[i]
            n=n-numbers[i]
    return result

while True:
    n=input("Enter number: ")
    if n=="":
        print("Program Exited")
        break
    n=int(n)
    if 1<=n<=3999:
        print("Roman numeral:",to_roman(n))
    else:
        print("Enter a number between 1 and 3999")
=======
def to_roman(n):
    numbers=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
    letters=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
    result=""
    for i in range(len(numbers)):
        while n>=numbers[i]:
            result+=letters[i]
            n=n-numbers[i]
    return result

while True:
    n=input("Enter number: ")
    if n=="":
        print("Program Exited")
        break
    n=int(n)
    if 1<=n<=3999:
        print("Roman numeral:",to_roman(n))
    else:
        print("Enter a number between 1 and 3999")
>>>>>>> d0542b93a7548d3b43db4e8759f70fc155b51744
