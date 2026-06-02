# ==============================================================================
# ⚠️ LANPhalanx — LEGAL DISCLAIMER
# This tool is developed strictly for educational and defensive security purposes.
# Authorized network administration and testing only. The developer assumes no 
# liability for any misuse or damage caused by this program.
# ==============================================================================

import os
import time
import sys
from scapy.all import ARP, Ether, srp

# ... (ബാക്കി നമ്മൾ ചെയ്ത അതേ കോഡ് താഴോട്ട് വരും)
import os
import time
import sys
from scapy.all import ARP, Ether, srp

def scan_network(ip_range):
    """നെ트워크 സ്കാൻ ചെയ്ത് നിലവിലുള്ള മാക് ഐഡികൾ എടുക്കുന്നു"""
    arp_request = ARP(pdst=ip_range)
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_packet = broadcast / arp_request
    
    allowed_answers = srp(arp_request_packet, timeout=2, verbose=False)[0]
    
    current_devices = set()
    for element in allowed_answers:
        mac = element[1].hwsrc
        current_devices.add(mac)
    return current_devices

def monitor():
    target_ip = "192.168.1.1/24" 
    
    print("\n" + "="*60)
    print("🛡️  LANPhalanx v1.0 — ACTIVATED!")
    print("Status: Scanning and protecting the Wi-Fi network...")
    print("="*60)
    
    print("[+] Initializing system... Mapping safe devices...")
    known_devices = scan_network(target_ip)
    print(f"[+] Done! Found {len(known_devices)} safe devices on the network.")
    print("[*] Monitoring started... Alert mode is ON!\n")
    
    while True:
        try:
            time.sleep(10)
            scanned_devices = scan_network(target_ip)
            
            for device in scanned_devices:
                if device not in known_devices:
                    print(f"⚠️  ALERT! INTRUDER DETECTED! Unknown MAC: {device}")
                    
                    # സിസ്റ്റം ഓഡിയോ സെർവർ ഉപയോഗിക്കാതെ നേരിട്ട് ടെർമിനൽ ബീപ്പ് അടിക്കുന്നു 🚨
                    # ഇത് 5 തവണ ബീപ്പ് സൗണ്ട് കേൾപ്പിക്കും
                    for _ in range(5):
                        sys.stdout.write('\a')
                        sys.stdout.flush()
                        time.sleep(0.2)
                    
                    known_devices.add(device)
                    
        except KeyboardInterrupt:
            print("\n[-] NetSentry stopped. System unprotected. 📡")
            sys.exit()

if __name__ == "__main__":
    monitor()

