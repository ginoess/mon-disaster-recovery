from datetime import datetime
import subprocess
import requests
import time
def log(message):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open('incidents.log', 'a') as file:
        file.write(f"{current_time} - {message}\n")
while True:
	try:
		requests.get('http://localhost:8080/health')
		log("Serveur UP")
	except:
		log("Serveur DOWN")
		subprocess.run(["sudo", "docker", "start", "mon-disaster-recovery_web_1"])
		log("Auto-recovery déclenché")
	time.sleep(10)
