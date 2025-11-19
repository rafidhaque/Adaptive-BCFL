import requests
import time
import csv
import datetime

url = "http://localhost:26657/status"
output_file = "experiment_data.csv"

print(f"Logging Block Latency to {output_file}...")

with open(output_file, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Time_Elapsed", "Block_Height", "Instant_TPS"])
    
    start_time = time.time()
    last_height = 0
    last_check_time = start_time

    while True:
        try:
            # Ask CometBFT for status
            response = requests.get(url).json()
            
            # Get current height
            current_height = int(response['result']['sync_info']['latest_block_height'])
            now = time.time()
            
            # Calculate how many blocks we made since last check
            blocks_made = current_height - last_height
            time_diff = now - last_check_time
            
            # Avoid division by zero
            if time_diff > 0 and last_height > 0:
                # Rough TPS estimate (Blocks per second)
                # Note: This will drop to near 0 during the attack
                tps = blocks_made / time_diff
                
                elapsed = round(now - start_time, 2)
                print(f"Time: {elapsed}s | Height: {current_height} | Speed: {tps:.2f} blocks/s")
                writer.writerow([elapsed, current_height, tps])
                f.flush()

            last_height = current_height
            last_check_time = now
            
        except Exception as e:
            print(f"Connection Error: {e}")
        
        # Poll every 1 second
        time.sleep(1)
