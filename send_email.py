import smtplib, ssl
import os


# This function sends an email notification
def sendEmail(message):
    print("email is being sent")
    host = "smtp.gmail.com"
    port = 465

    username = "sender_email"
    password = "sender_email_password"

    receiver = "receiver_email"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, message)
