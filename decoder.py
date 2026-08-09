from web3 import Web3

TX_HASH = '0x...'
RPC = 'https://mainnet.infura.io/v3/...'
w3 = Web3(Web3.HTTPProvider(RPC))

try:
    receipt = w3.eth.get_transaction_receipt(TX_HASH)
    print(f"Status: {'Success' if receipt['status'] == 1 else 'Failed'}")
    print(f"Gas Used: {receipt['gasUsed']}")
    print(f"Block Number: {receipt['blockNumber']}")
    
    # Decode Logs (Events)
    for log in receipt['logs']:
        if log['address] == TARGET:
            print(f"Event Emitted: {log['topics']}")
except Exception as e:
    print(f"Error decoding: {e}")