import os
from email.message import EmailMessage 
import ssl
import smtplib

email_sender = 'przybylskixavier30@gmail.com' 
email_password = 'djma lcgi psdm eqoy'
email_receiver = input("What's the email? ")

subject = 'dang man'
body = """
This is not supposed to be happening right now!!! ALERT ALERT EMAIL DOWN EMAIL DOWN
"""

em = EmailMessage()
em['From'] = email_sender
em['To'] = email_receiver
em['Subject'] = subject
em.set_content(body)

context = ssl.create_default_context()

with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
    smtp.login(email_sender, email_password) #This logs into the gmail account
    amount = int(input("How much would you like to send? "))
    for i in range(amount):
        smtp.sendmail(email_sender, email_receiver, em.as_string()) #This sends the email