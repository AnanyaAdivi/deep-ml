import math
def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    if not factors:
        return 1.0

    summ=sum(math.log(f) for f in factors)
    return math.exp(summ/len(factors))    
    pass

