import requests
import sys

# The commands that match the logic inside your app.go
CMD_PESSIMISTIC = "switch_to_pessimistic"
CMD_OPTIMISTIC  = "switch_to_optimistic"

# CHANGED: _commit -> _async
url = "http://localhost:26657/broadcast_tx_async"

def send_command(cmd_string):
    # 1. Convert the command string to Hex (CometBFT requirement)
    # "switch_to..." -> bytes -> "737769..."
    tx_hex = cmd_string.encode('utf-8').hex()
    
    print(f"Sending command: '{cmd_string}'...")
    
    try:
        # 2. Send it to the node (Fire and Forget)
        # We accept the response immediately without waiting for execution
        response = requests.get(f"{url}?tx=0x{tx_hex}")
        
        if response.status_code == 200:
            # A 200 OK from async endpoint just means it was received, not executed.
            print("✅ Success! Command sent to the blockchain mempool.")
            print("It will be processed once the current backlog is cleared.")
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