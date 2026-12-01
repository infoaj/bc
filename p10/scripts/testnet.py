from web3 import Web3
from dotenv import load_dotenv
import os

# .env load karo
load_dotenv()

# RPC URL environment mathi lo
rpc_url = os.getenv("SEPOLIA_RPC_URL")

if not rpc_url:
    print("SEPOLIA_RPC_URL not found in .env")
    exit()

# Blockchain sathe connect
w3 = Web3(Web3.HTTPProvider(rpc_url))

if not w3.is_connected():
    print("Connection Failed!")
    exit()

print("Connected to Ethereum Sepolia!")

# Chain ID
chain_id = w3.eth.chain_id
print("Chain ID:", chain_id)

# Latest block
latest_block = w3.eth.block_number
print("Latest Block:", latest_block)

if chain_id == 11155111:
    print("Correct Sepolia Network!")
else:
    print("Wrong Network!")