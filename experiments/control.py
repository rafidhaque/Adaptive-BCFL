import requests
import sys

# The commands that match the logic inside your app.go
CMD_PESSIMISTIC = "switch_to_pessimistic"
CMD_OPTIMISTIC  = "switch_to_optimistic"

# We use broadcast_tx_commit for control signals because we want to be 
# 100% sure the blockchain processed the mode switch before we move on.
url = "http://localhost:26657/broadcast_tx_commit"

def send_command(cmd_string):
    # 1. Convert the command string to Hex (CometBFT requirement)
    # "switch_to..." -> bytes -> "737769..."
    tx_hex = cmd_string.encode('utf-8').hex()
    
    print(f"Sending command: '{cmd_string}'...")
    
    try:
        # 2. Send it to the node
        # Note: We prepend "0x" to tell CometBFT it is hex
        response = requests.get(f"{url}?tx=0x{tx_hex}")
        
        # 3. Parse Response
        if response.status_code == 200:
            data = response.json()
            # CometBFT returns a 'check_tx' and 'deliver_tx' code. 0 means OK.
            if 'result' in data and 'check_tx' in data['result']:
                 code = data['result']['check_tx'].get('code', -1)
                 if code == 0:
                     print("✅ Success! Command accepted by Blockchain.")
                     print("Check your Go Terminal (Terminal 2) to see the switch!")
                 else:
                     print(f"❌ Blockchain rejected transaction. Code: {code}")
            else:
                print(f"⚠️  Unexpected response format: {data}")
        else:
            print(f"❌ HTTP Error: {response.text}")
            
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        print("Is the CometBFT node (Terminal 1) running?")

if __name__ == "__main__":
    # Simple CLI logic
    if len(sys.argv) < 2:
        print("Usage: python control.py [pessimistic|optimistic]")
        print("Example: python control.py pessimistic")
    elif sys.argv[1] == "pessimistic":
        send_command(CMD_PESSIMISTIC)
    elif sys.argv[1] == "optimistic":
        send_command(CMD_OPTIMISTIC)
    else:
        print(f"Unknown argument: {sys.argv[1]}")
        print("Usage: python control.py [pessimistic|optimistic]")
