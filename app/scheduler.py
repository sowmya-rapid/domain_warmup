# import schedule
# import threading
# import time
# from app.warmup.engine import run_daily_warmup

# def job():
#     print("Running daily warm-up job")
#     run_daily_warmup()

# def run_scheduler():
#     schedule.every().day.at("10:00").do(job)
#     # schedule.every(1).minutes.do(job)
#     while True:
#         schedule.run_pending()
#         time.sleep(1)

# def start_scheduler():
#     thread = threading.Thread(target=run_scheduler, daemon=True)
#     thread.start()




import schedule
import threading
import time
from app.warmup.engine import run_daily_warmup

run_count = 0  

def job():
    global run_count

    if run_count >= 2:
        print("TEST COMPLETE: Scheduler stopped after 2 runs")
        return schedule.CancelJob  

    run_count += 1
    print(f"Scheduler run #{run_count}")
    run_daily_warmup()

def run_scheduler():
    schedule.every(1).minutes.do(job)

    while True:
        schedule.run_pending()
        time.sleep(1)

def start_scheduler():
    threading.Thread(target=run_scheduler, daemon=True).start()
