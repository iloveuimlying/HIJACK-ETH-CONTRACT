Quick Start*
Installation*

# Clone the repository
git clone https://github.com/iloveuimlying/hijack-eth-contract.git
cd eth-withdraw-toolkit

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

Configuration*
Create a .env file in the root directory with your credentials:
RPC_URL=https://mainnet.infura.io/v3/YOUR_INFURA_PROJECT_ID
PRIVATE_KEY=0xYOUR_PRIVATE_KEY
CONTRACT_ADDRESS=0xTARGET_CONTRACT_ADDRESS

Usage*
Check for Vulnerabilities*
Before executing any transaction, verify if the contract's withdraw function is vulnerable.
python src/check_vulnerability.py

Output Example:
[+] Vulnerable: Gas estimate is 45000. Likely permissionless.

Identify Contract Owner*
If the vulnerability check fails, check if the function is protected by an onlyOwner modifier.
python src/get_owner.py

Output Example:
Contract Owner: 0x1234567890abcdef1234567890abcdef12345678
Owner Balance: 1.5 ETH
Monitor Contract Balance

Keep an eye on the contract's ETH balance to catch liquidity inflows.
python src/monitor_balance.py

Output Example:
Monitoring 0x123...
Balance Changed: 10.5 ETH -> 10.7 ETH

Execute Withdrawal*
Run the main script to sign and send the transaction.
python src/main.py

Output Example:
Target: 0x123...
Contract Balance: 10.7 ETH
Transaction Sent! Hash: 0xabc...
Check Etherscan: https://etherscan.io/tx/0xabc...
SUCCESS! ETH Drained.

Decode Transaction Receipt*
After sending a transaction, decode the receipt for detailed analysis.
python src/decoder.py

Output Example:
Status: Success
Gas Used: 45000
Block Number: 18000000
Event Emitted: ['0xddf25b...]

Project Structure*
eth-withdraw-toolkit/
├── .env                  # Environment variables (not committed)
├── .gitignore            # Git ignore rules
├── LICENSE               # MIT License
├── README.md             # This file
├── requirements.txt      # Python dependencies
├── setup.py              # Package setup
├── src/                  # Source code
│   ├── __init__.py
│   ├── main.py           # Main transaction executor
│   ├── check_vulnerability.py  # Vulnerability checker
│   ├── get_owner.py      # Owner identifier
│   ├── monitor_balance.py # Balance watcher
│   ├── decoder.py        # Transaction decoder
│   └── utils.py          # Helper functions
└── tests/                # Unit tests
    ├── __init__.py
    └── test_withdraw.py  # Test cases

Security Best Practices*
Never Hardcode Private Keys: Use the .env file and load variables with python-dotenv.
Test on Testnet: Always test your scripts on a testnet (e.g., Sepolia) before running on Mainnet.
Use a Dedicated Wallet: Use a hardware wallet or a dedicated hot wallet for transactions to minimize exposure.
Estimate Gas: Always estimate gas before sending a transaction to avoid underpayment or overpayment.
Nonce Management: Ensure you are using the correct nonce for your wallet to avoid transaction reverts.

How It Works*
Vulnerability Check*
The check_vulnerability.py script attempts to estimate the gas for a withdraw() call from a random address. If the gas estimate succeeds, it indicates that the function is likely permissionless (i.e., any address can call it). If it reverts, the function may be protected by modifiers like onlyOwner.

Owner Identification*
The get_owner.py script reads the owner variable from the contract's storage. This helps determine if the withdraw function is protected by an onlyOwner modifier.

Balance Monitoring*
The monitor_balance.py script polls the contract's balance every 5 seconds and prints any changes. This is useful for catching liquidity inflows or outflows.

Transaction Execution*
The main.py script builds, signs, and sends a transaction to the contract's withdraw() function. It includes error handling and waits for the transaction receipt to confirm success.

Transaction Decoding*
The decoder.py script parses the transaction receipt and logs, providing detailed information about the transaction, such as gas used, block number, and emitted events.


https://notrack.ai/
