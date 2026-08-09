import pytest
from web3 import Web3

def test_connection():
    w3 = Web3(Web3.HTTPProvider('https://mainnet.infura.io/v3/...'))
    assert w3.is_connected()

def test_balance_check():
    w3 = Web3(Web3.HTTPProvider('https://mainnet.infura.io/v3/...'))
    balance = w3.eth.get_balance('0x...')
    assert balance > 0