# JARVIDS
An AI-based Network Intrusion Detection System (final year project, TM471).
It classifies network flows into normal traffic and seven attack types using an XGBoost model.

## Parts
- **API Code** – FastAPI service that runs the detection model
- **project code** – desktop application (scan, real-time monitor, dashboard, history)
- **test attack** – script that sends a simulated attack for testing

## How to run
1. `pip install -r requirements.txt`
2. Start the API: `python "API Code/API.py"`
3. Start the app: `python "project code/MY project .py"` (login: admin / admin)
4. Real-Time Monitor needs Wireshark (TShark) and Npcap installed.
