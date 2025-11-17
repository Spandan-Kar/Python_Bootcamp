student_scores= [181,150,130,178,99,76,111,117,87,59,65,193,82]

total_sum= sum(student_scores)

print(f"The total sum of marks is {total_sum}")

max_score= 0
for score in student_scores:
    if(score > max_score):
        max_score= score

print(f"The highest mark is {max_score}")