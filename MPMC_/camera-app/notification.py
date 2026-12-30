import os,smtplib,ssl
from email.message import EmailMessage

smtp_server="smtp.gmail.com"
smtp_port=465
smtp_user=os.getenv('smtp_user')
smtp_pass= os.getenv('smtp_pass')
to_mail=smtp_user

def notify():
    msg=EmailMessage()
    msg['Subject']='Motion Alert'
    msg['From']=smtp_user
    msg['To']=to_mail
    msg.set_content("Motion Detected! Recording Started")
    context=ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_server,smtp_port,context=context) as server:
        server.login(smtp_user,smtp_pass)
        server.send_message(msg)
    print("Secure email notification sent")