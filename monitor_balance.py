from web3 import Web3
import time

TARGET = '0x...'
RPC = 'https://mainnet.infura.io/v3/...'
w3 = Web3(Web3.HTTPProvider(RPC))

print(f"Monitoring {TARGET}...")
last_balance = w3.eth.get_balance(TARGET)

while True:
    current_balance = w3.eth.get_balance(TARGET)
    if current_balance != last_balance:
        print(f"Balance Changed: {w3.from_wei(last_balance, 'ether')} -> {w3.from_wei(current_balance, 'ether')} ETH")
        last_balance = current_balance
    time.sleep(5) # Check every 5 seconds