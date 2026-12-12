<<<<<<< HEAD
def spiral(matrix):
    result=[]
    while matrix:
        result+=matrix.pop(0)
        if matrix:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result+=matrix.pop()[::-1]
        if matrix:
            for row in matrix[::-1]:
                result.append(row.pop(0))
    return result

while True:
    data=input("Enter matrix:")
    if data=="":
        print("Program Exited")
        break
    matrix = [list(map(int,row.split())) for row in data.split(";")]
    print("Spiral Order:",spiral(matrix))
=======
def spiral(matrix):
    result=[]
    while matrix:
        result+=matrix.pop(0)
        if matrix:
            for row in matrix:
                result.append(row.pop())
        if matrix:
            result+=matrix.pop()[::-1]
        if matrix:
            for row in matrix[::-1]:
                result.append(row.pop(0))
    return result

while True:
    data=input("Enter matrix:")
    if data=="":
        print("Program Exited")
        break
    matrix = [list(map(int,row.split())) for row in data.split(";")]
    print("Spiral Order:",spiral(matrix))
>>>>>>> d0542b93a7548d3b43db4e8759f70fc155b51744
