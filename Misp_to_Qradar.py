from pymisp import PyMISP
import requests
import urllib3


misp_url = 'your misp url'
misp_key = 'your misp auth key'  
misp_verify = False


qradar_ip = 'your qradar ip'
qradar_api_token = 'your qradar api token'
qradar_url = f"your qradar url"

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_misp_iocs():
    try:
        misp = PyMISP(misp_url, misp_key, ssl=False)
        results = misp.search(controller='attributes')
        
        
        if isinstance(results, dict) and 'Attribute' in results:
            attributes = results['Attribute']
            print(f"[DEBUG] Found {len(attributes)} attributes")
            return [attr['value'] for attr in attributes]
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

def add_to_qradar(ioc):
    headers = {
        'SEC': qradar_api_token, 
        'Content-Type': 'application/json'
    }
    
    url = f"https://{qradar_ip}/api/reference_data/sets/test?value={ioc}"
    
    try:
        
        response = requests.post(url, headers=headers, verify=False)
        
        
        print(f"[DEBUG] QRadar Status: {response.status_code}")
        
        if response.status_code == 200 or response.status_code == 201:
            print(f"[+] Added {ioc} to QRadar")
        else:
            print(f"[-] QRadar rejected {ioc}: Status {response.status_code}, Response: {response.text}")
    except Exception as e:
        print(f"[-] Failed to add {ioc}: {e}")


iocs = get_misp_iocs()
print(f"[*] Found {len(iocs)} IOCs, starting transfer...")
for ioc in iocs:
    add_to_qradar(ioc)