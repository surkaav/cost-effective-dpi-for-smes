#!/usr/bin/env python3
import json
import time
import os
import random
from datetime import datetime

def generate_live_logs():
    # Ensure log directories exist
    os.makedirs('/var/log/mercury', exist_ok=True)
    os.makedirs('/var/log/snort', exist_ok=True)

    mercury_file = '/var/log/mercury/mercury.json'
    snort_file = '/var/log/snort/alert.json'

    print("🔥 Generating live logs for DPI dashboard...")

    counter = 0
    while True:
        try:
            counter += 1
            timestamp = datetime.now().isoformat()

            # Generate Mercury log entry
            mercury_entry = {
                "timestamp": timestamp,
                "src_ip": f"192.168.1.{random.randint(10, 200)}",
                "dst_ip": f"{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}",
                "protocol": random.choice(["HTTPS", "HTTP", "DNS"]),
                "fingerprints": {
                    "tls": {
                        "server_name": random.choice(["google.com", "github.com", "suspicious-site.evil"])
                    }
                },
                "threat_score": random.randint(0, 95) if random.randint(1, 10) == 1 else random.randint(0, 20)
            }

            with open(mercury_file, 'a') as f:
                f.write(json.dumps(mercury_entry) + '\n')

            # Generate Snort log occasionally
            if random.randint(1, 3) == 1:
                snort_entry = {
                    "timestamp": timestamp,
                    "gid": "1",
                    "sid": str(random.randint(1000001, 1000100)),
                    "src_addr": f"192.168.1.{random.randint(10, 200)}",
                    "dest_addr": f"{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}.{random.randint(1, 255)}",
                    "proto": random.choice(["TCP", "UDP"]),
                    "priority": random.randint(1, 4),
                    "msg": random.choice([
                        "HTTP Traffic Detection",
                        "HTTPS Traffic Detection", 
                        "MALWARE-CNC Suspicious connection"
                    ])
                }

                with open(snort_file, 'a') as f:
                    f.write(json.dumps(snort_entry) + '\n')

            print(f"\r🔄 Generated {counter} log entries", end="", flush=True)
            time.sleep(5)

        except KeyboardInterrupt:
            print(f"\n✅ Stopped. Generated {counter} log entries total.")
            break

if __name__ == "__main__":
    generate_live_logs()
