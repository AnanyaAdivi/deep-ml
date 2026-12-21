import math
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    # dx=b[0]-a[0]
    # dy=b[1]-a[1]
    # return math.sqrt(dx**2+dy**2)
    diff=[(y-x)**2 for x,y in zip(a,b)]
    return math.sqrt(sum(diff))
    pass
    