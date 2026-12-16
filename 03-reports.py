import psutil
import csv
import json
import time
from datetime import datetime

def getAlerts():
    filtered_properties = []
    cpu_count = psutil.cpu_count()
    print(cpu_count)

    for proc in psutil.process_iter():
        cpu = proc.cpu_percent() # initialization

    time.sleep(1)

    for proc in psutil.process_iter(["pid", "name", "status", "cpu_percent"]):
        data = proc.info # dictionary

        """
        pid = proc.pid
        name = proc.name()
        status = proc.status()
        cpu = proc.cpu_percent() # acumulated
        """

        # Normalization of cpu_percent
        data["cpu_percent"] = data["cpu_percent"] / cpu_count

        if data["cpu_percent"] > 3:
            filtered_properties.append(data)

    return filtered_properties


def generateJSON(alerts: list):
    """""
    pass #noop
    """
    timeStamp = datetime.now().strftime("%Y-%m-%d_%H-M-%S")
    fileName = f"report_{timeStamp}.json"

    with open(fileName, "w") as file:
        json.dump(alerts, file, indent=4)

def generateCSV(alerts: list):
    if not alerts: return
    
    headers = alerts[0].keys() 
    timeStamp = datetime.now().strftime("%Y-%m-%d_%H-M-%S")
    fileName = f"report_{timeStamp}.csv"

    # newline="": needed for windows (0D0A -> 0A) 
    with open(fileName, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(alerts)

if __name__ == "__main__":  # Executed only on a terminal
    alerts = getAlerts()
    print(alerts)
    generateJSON(alerts)
    generateCSV(alerts)