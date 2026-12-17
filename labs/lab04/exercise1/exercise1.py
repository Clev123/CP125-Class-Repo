# Lab 04 Exercise 1: Above the Class Average
def count_above_average(score):
    if len(score) == 0:
        return 0
    above_average = []
    average = sum(score) / len(score)
    for i in range (len(score)):
        if score[i] > average:
            above_average.append(score[i])
    return len(above_average)
        