import requests
import threading
import json
import random
import time

# Note: Port 26657 is where we send TXs. 
# Port 26658 is where Go talks to CometBFT internally.
url = "http://localhost:26657/broadcast_tx_commit"

def spam_worker(worker_id):
    count = 0
    while True:
        # Just random noise
        tx_hex = f"worker_{worker_id}_{random.randint(0, 999999)}".encode('utf-8').hex()
        try:
            # We use "0x" prefix for hex
            requests.get(f"{url}?tx=0x{tx_hex}")
            count += 1
            if count % 10 == 0:
                print(f"Thread {worker_id} sent {count} txs")
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)

print("Starting 5 threads...")
for i in range(5):
    t = threading.Thread(target=spam_worker, args=(i,))
    t.start()
