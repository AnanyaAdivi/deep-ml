def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    total=sum(weights)
    if total==0:
        return 0
    final=sum(s*w for s,w in zip(scores,weights))    
    return final/total
