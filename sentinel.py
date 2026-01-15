from utils import follow_file
from detector import rule_based_detection
from alerts import console_alert

log_file = "logs/app.log"

print("📡 Sentinel started... Monitoring logs in real-time")

for line in follow_file(log_file):
    if rule_based_detection(line):
        console_alert(line)