import subprocess
import time
from flask import Flask, request

app = Flask(__name__)

def send(key, times=1):
    """Send a RAX30 key; a failed irsend answers 500 instead of looking sent."""
    for i in range(times):
        if i:
            time.sleep(0.25)
        if subprocess.run(["/usr/bin/irsend", "SEND_ONCE", "RAX30", key]).returncode != 0:
            return {"error": f"irsend failed for {key}"}, 500
    return {}

@app.route('/health', methods=['GET'])
def status():
    return {
        "status": "running"
    }

@app.route('/rax30/power', methods=['POST'])
def send_key_power():
    return send("KEY_POWER")

# Yamaha's discrete codes, not on the remote: repeating them is harmless,
# unlike KEY_POWER.
@app.route('/rax30/power/on', methods=['POST'])
def send_key_power_on():
    return send("KEY_POWERON")

@app.route('/rax30/power/off', methods=['POST'])
def send_key_standby():
    return send("KEY_STANDBY")

@app.route('/rax30/input', methods=['PUT'])
def select_input():
    return send("KEY_" + request.json['src'].upper())

@app.route('/rax30/volume/up', methods=['POST'])
def increase_volume():
    return send("KEY_VOLUMEUP", times=5)

@app.route('/rax30/volume/down', methods=['POST'])
def decrease_volume():
    return send("KEY_VOLUMEDOWN", times=5)
