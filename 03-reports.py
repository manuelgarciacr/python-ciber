import psutil
import csv
import json
import time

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

def generateJSON():
    pass # noop

def generateCSV():
    pass

if __name__ == "__main__": # Executed only on a terminal
    alerts = getAlerts()
    print(alerts)