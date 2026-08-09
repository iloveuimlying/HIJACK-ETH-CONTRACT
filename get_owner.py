from web3 import Web3

TARGET = '0x...'
RPC = 'https://mainnet.infura.io/v3/...'
w3 = Web3(Web3.HTTPProvider(RPC))

# Standard ERC20/Contract Owner ABI
ABI_OWNER = [
    {"constant": True, "inputs": [], "name": "owner", "outputs": [{"name": "", "type": "address"}], "type": "function"}
]

contract = w3.eth.contract(address=TARGET, abi=ABI_OWNER)
try:
    owner = contract.functions.owner().call()
    print(f"Contract Owner: {owner}")
    # Check if owner has tokens
    balance = w3.eth.get_balance(owner)
    print(f"Owner Balance: {w3.from_wei(balance, 'ether')} ETH")
except Exception as e:
    print(f"Owner check failed: {e}")