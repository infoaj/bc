
import os
from dotenv import load_dotenv
from web3 import Web3

load_dotenv()

# Sepolia connection
rpc_url = os.getenv("SEPOLIA_RPC_URL")
private_key = os.getenv("PRIVATE_KEY")

if not rpc_url or not private_key:
    raise Exception("RPC URL or Private Key missing in .env file")

w3 = Web3(Web3.HTTPProvider(rpc_url))

if not w3.is_connected():
    raise Exception("Failed to connect to Sepolia!")

print("Connected to Sepolia!")

# Wallet
account = w3.eth.account.from_key(private_key)
wallet_address = account.address

print("Wallet:", wallet_address)

# Wallet balance
balance = w3.eth.get_balance(wallet_address)
print("Wallet Balance:", w3.from_wei(balance, "ether"), "ETH")

# Check network
if w3.eth.chain_id != 11155111:
    raise Exception("Wrong Network! Please connect to Sepolia.")

# Read contract address
with open("contracts/address.txt", "r") as f:
    contract_address = f.read().strip()

contract_address = Web3.to_checksum_address(contract_address)

print("Contract Address:", contract_address)

# Check deployed contract code
contract_code = w3.eth.get_code(contract_address)

print("Contract Code Size:", len(contract_code))

if len(contract_code) == 0:
    raise Exception("No contract deployed at this address on Sepolia!")

# Load ABI
with open("contracts/abi.json", "r") as f:
    abi = f.read()

import json
abi = json.loads(abi)

# Contract object
contract = w3.eth.contract(
    address=contract_address,
    abi=abi
)

# Read value
print("\n--- Reading Contract ---")

current_number = contract.functions.getNumber().call()
print("Current Number:", current_number)

# User input
new_number = int(input("\nEnter new number: "))

# Estimate gas
print("\nEstimating Gas...")

gas_estimate = contract.functions.setNumber(new_number).estimate_gas({
    "from": wallet_address
})

print("Estimated Gas:", gas_estimate)

# Nonce
nonce = w3.eth.get_transaction_count(wallet_address, "pending")

# EIP-1559 transaction
latest_block = w3.eth.get_block("latest")
base_fee = latest_block.get("baseFeePerGas")

if base_fee is not None:

    priority_fee = w3.to_wei(1, "gwei")

    transaction = contract.functions.setNumber(new_number).build_transaction({
        "from": wallet_address,
        "nonce": nonce,
        "chainId": 11155111,
        "gas": gas_estimate + 20000,
        "maxPriorityFeePerGas": priority_fee,
        "maxFeePerGas": base_fee + priority_fee
    })

else:

    transaction = contract.functions.setNumber(new_number).build_transaction({
        "from": wallet_address,
        "nonce": nonce,
        "chainId": 11155111,
        "gas": gas_estimate + 20000,
        "gasPrice": w3.eth.gas_price
    })

# Sign transaction
signed_tx = account.sign_transaction(transaction)

# Send transaction
print("\nSending Transaction...")

tx_hash = w3.eth.send_raw_transaction(
    signed_tx.raw_transaction
)

print("Transaction Hash:", tx_hash.hex())

# Wait for confirmation
print("\nWaiting for confirmation...")

receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Transaction Status:", receipt.status)

if receipt.status == 1:

    print("Transaction Successful!")

    updated_number = contract.functions.getNumber().call()

    print("Updated Number:", updated_number)

else:

    print("Transaction Failed!")
