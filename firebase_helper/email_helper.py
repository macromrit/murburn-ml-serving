# import os
# from email.message import EmailMessage

# # adding a layer of security 
# import ssl # secured state layer

# import smtplib

# def sendEmail(body: str, email_receiver: str ="amritsubramanian.c@gmail.com"):
#     # password = os.environ.get("gmail_16_character_app_passkey")
#     password = "ouvw rwfa vzdo gajv"
#     email_sender = "murburn.concept@gmail.com"

#     subject = "You received a query regarding murburn from the portal that'hosted"
    
#     em = EmailMessage()
#     em['From'] = email_sender
#     em["To"] = email_receiver
#     em["Subject"] = subject
#     em.set_content(body)
    
#     context = ssl.create_default_context()

#     with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp: # email-server, port
#         smtp.login(email_sender, password)
#         smtp.sendmail(email_sender, email_receiver, em.as_string())


# if __name__ == "__main__":
#     # sendEmail('Hello.. its Amrit from murburn to amrit in amrit.. confusing huh??')
#     pass