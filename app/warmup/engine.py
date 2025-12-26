from app.warmup.planner import daily_limit
from app.warmup.safety import is_safe_to_send
from app.email.smtp import send_email
from app.email.templates import simple_template
from app import state

# def run_daily_warmup():
#     state.emails_sent_today = 0  
#     day = 1
#     bounce_rate = 0.0
#     spam_rate = 0.0

#     if not is_safe_to_send(bounce_rate, spam_rate):
#         print("Warm-up paused due to safety rules")
#         return

#     limit = daily_limit(day)
#     print(f"Sending {limit} warm-up emails today")

#     for i in range(limit):
#         # Dummy values for now
#         send_email(
#             smtp_host="smtp.gmail.com",
#             smtp_port=587,
#             username="your_email@gmail.com",
#             password="app_password",
#             from_email="your_email@gmail.com",
#             to_email="test@example.com",
#             subject="Hello",
#             body=simple_template()
#         )

def run_daily_warmup():
    
    if not state.current_domain:
        print("No domain set. Skipping warm-up run.")
        return

    # reset count for this run
    state.emails_sent_today = 0

    day = 1
    bounce_rate = 0.0
    spam_rate = 0.0

    if not is_safe_to_send(bounce_rate, spam_rate):
        print("Warm-up paused due to safety rules")
        return

    limit = daily_limit(day)
    print(f"Sending {limit} warm-up emails today for {state.current_domain}")

    from_email = f"warmup@{state.current_domain}" 

    for _ in range(limit):
        send_email(
            smtp_host="smtp.gmail.com",
            smtp_port=587,
            username="dummy",
            password="dummy",
            from_email=from_email,
            to_email="test@example.com",
            subject="Hello",
            body=simple_template()
        )
