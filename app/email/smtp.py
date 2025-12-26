# import smtplib
# from email.mime.text import MIMEText

# def send_email(
#     smtp_host,
#     smtp_port,
#     username,
#     password,
#     from_email,
#     to_email,
#     subject,
#     body
# ):
#     msg = MIMEText(body)
#     msg["Subject"] = subject
#     msg["From"] = from_email
#     msg["To"] = to_email

#     server = smtplib.SMTP(smtp_host, smtp_port)
#     server.starttls()
#     server.login(username, password)
#     server.send_message(msg)
#     server.quit()

#     print(f"Email sent to {to_email}")




import time
from app import state


MOCK_SMTP = True  
def send_email(
    smtp_host,
    smtp_port,
    username,
    password,
    from_email,
    to_email,
    subject,
    body
):
    if MOCK_SMTP:
        # Simulate network delay
        time.sleep(0.5)
        state.emails_sent_today += 1 
        state.total_emails_sent += 1 

        print("MOCK SMTP EMAIL SENT")
        print(f"From   : {from_email}")
        print(f"To     : {to_email}")
        print(f"Subject: {subject}")
        print("-" * 40)
        return

    # REAL SMTP (used later)
    import smtplib
    from email.mime.text import MIMEText

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = to_email

    server = smtplib.SMTP(smtp_host, smtp_port)
    server.starttls()
    server.login(username, password)
    server.send_message(msg)
    server.quit()
