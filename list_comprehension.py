# # For Loop
# numbers= [1,2,3,4,5,6,7,8,9,10]
# new_numbers= [n**3 for n in numbers]
#
# # for n in numbers:
# #     x= n ** 3
# #     new_numbers.append(x)
# #
# print(new_numbers)

import pandas

student_data= {
    "students": ["Spandan","Charlie","Maxwell","Robinson"],
    "marks":[95,93,88,90]
}

student_data_frame= pandas.DataFrame(student_data)
# print(student_data_frame)

for (key,value) in student_data_frame.items():
    print(value)