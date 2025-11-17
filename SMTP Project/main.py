import smtplib

email= input("Sender Email: ")
receiver_email= input("Receiver Email: ")

subject= input("Subject: ")
message= input("Message: ")

text= f"Subject: {subject} \n\n {message}"

app_password="naauxygxijhdolvp"

server= smtplib.SMTP("smtp.gmail.com",580)
server.starttls()
server.login(email, app_password)
server.sendmail(email, receiver_email, text)

print(f"Email has been sent to {receiver_email}")