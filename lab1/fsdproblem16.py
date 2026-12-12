def merge(intervals):
    intervals.sort()
    result = []
    for start, end in intervals:
        if not result or start>result[-1][1]:
            result.append([start,end])
        else:
            result[-1][1]=max(result[-1][1], end)
    return result

intervals=[[1,3],[8,10],[2,6],[15,18]]
print(merge(intervals))
