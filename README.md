# SOC-Automation-MISP-QRadar

SOC-Automation: MISP to QRadar Sync
This project automates the synchronization of Indicators of Compromise (IOCs) from MISP (Threat Intelligence Platform) to IBM QRadar (SIEM). By automating this workflow, the script eliminates manual data entry, reduces human error, and accelerates the detection of potential threats.

 How it Works
Fetch: The script queries the MISP API for the latest threat attributes (e.g., malicious IP addresses).

Process: It parses the JSON response to isolate actionable indicators.

Inject: It securely pushes the indicators into a predefined Reference Set in QRadar via the REST API.

 Prerequisites
Before running the script, ensure you have the following installed:

Python 3.x

PyMISP library

requests library

You can install the required libraries using pip:

Bash
pip install pymisp requests
 Configuration
Security Warning: Do not hardcode your real API keys in the script. Instead, replace the placeholders with your environment details:

MISP_URL: Your MISP instance URL.

MISP_KEY: Your MISP authentication key.

QRADAR_URL: Your QRadar console URL.

SEC_TOKEN: Your QRadar authorized service token.

 Usage
Configure your API keys in the script.

Run the script from your terminal:

Bash
python misp_to_qradar.py
Verify the synchronization by checking the Reference Set Editor in your QRadar console.

 Disclaimer
This tool is intended for educational purposes and lab environments. Always test scripts in a controlled environment before deploying them in a production SOC.
