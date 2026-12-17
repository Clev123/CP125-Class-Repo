# Lab 04 Exercise 2: Judges' Final Score
def calculate_final_score(scores):
    average = []
    if len(scores) < 3:
        return 0
    for i in range (len(scores)):
        if scores[i] != max(scores) and scores[i] != min(scores):
            average.append(scores[i])
    final_score = sum(average) / len(average)
    return final_score