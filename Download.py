import os
import subprocess
from flask import Flask, jsonify

app = Flask(__name__)

# यह हिस्सा विंडोज फाइल को लिंक से पकड़ेगा और चलाएगा
@app.route('/start-everything', methods=['POST'])
def start_vm():
    # यह लिंक सीधे आपके सर्वर में विंडोज 11 को बूट करेगा
    iso_url = "https://archive.org/download/tiny-11-NTdev/tiny11%20b1.iso"
    
    # कमांड जो क्लाउड में विंडोज स्टार्ट करेगी
    # -cdrom के जरिए हम सीधे लिंक वाली फाइल को बूट कर रहे हैं
    boot_cmd = f"qemu-system-x86_64 -m 4G -cdrom {iso_url} -vnc :0 -device virtio-net,netdev=vlan0 -netdev user,id=vlan0"
    
    subprocess.Popen(boot_cmd, shell=True)
    return jsonify({"message": "Powering On... Windows 11 is booting from the cloud link."})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
