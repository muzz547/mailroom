# Mailroom starts here. We grow this file one lesson-sized step at a time.
# The logic lives in mailroom.py (tested in checks.py); this file only runs it and prints.
from mailroom import read_subscribers, subscriber_report

subscriber_path: str = "data/subscribers.csv"
subscriber_text: str = read_subscribers(subscriber_path)
print(subscriber_report(subscriber_text))
