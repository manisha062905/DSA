import math

def distance(p1, p2):
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def closest_pair(points):
    min_dist=float('inf')
    pair=(None,None)
    n=len(points)

    for i in range(n):
        for j in range(i+1,n):
            d=distance(points[i],points[j])
            if d<min_dist:
                min_dist=d
                pair=(points[i],points[j])
    return pair,min_dist

print(closest_pair([(0, 0), (1, 1), (4, 5), (13, 6)]))