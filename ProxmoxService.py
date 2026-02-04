import requests
import os
from dotenv import load_dotenv

load_dotenv()

headers = {"Authorization": os.getenv("PVEAUTH")}
startParams = {"command": './home/wisecam/atm9/runserver.sh'}
stopParams = {"command": './home/wisecam/atm9/stopserver.sh'}

class ProxmoxService:
    
    def start_minecraft_server(self):
        response = requests.post(os.getenv("START_URL"), params=startParams, headers=headers, verify=False)
        return response.status_code
    
    def check_minecraft_vm(self):
        status_response = requests.get(os.getenv("STATUS_URL"), headers=headers, verify=False)
        status_data = status_response.json().get("data")
        print(status_response.status_code)
        return status_data["status"]
    
    def start_minecraft_vm(self):
        response = requests.post(os.getenv("START_VM_URL"), headers=headers, verify=False)
        print(response.status_code)
        return response.status_code
    

    def stop_minecraft_server(self): 
        response = requests.post(os.getenv("STOP_URL"), params=stopParams, headers=headers, verify=False)
        return response.status_code