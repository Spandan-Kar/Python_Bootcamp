# # with open("a_file.txt") as file:
# #     file.read()
#
# try:
#     file = open("a_file.txt")
#     my_dictionary= {"love":"anika"}
#     print(my_dictionary["love"])
# except FileNotFoundError:
#     file= open("a_file.txt","w")
#     file.write("Something")
# except KeyError as error_message:
#     print(f"That key {error_message} does not exist")
# else:
#     content= file.read()
#     print(content)
# finally:
#     raise TypeError("This is an error that I made up")



height= float(input("Enter height: "))
weight= float(input("Enter weight: "))

if height > 3:
    raise ValueError("Human height should not be over 3 metres")

bmi= weight / height ** 2
print(bmi)