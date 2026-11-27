import json
from web3 import Web3

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    print("Blockchain connection failed!")
    exit()

print("Connected to Ganache!")

# Load ABI
with open("compiled.json", "r") as file:
    compiled_data = json.load(file)

abi = compiled_data["abi"]

# Enter contract address
contract_address = input("Enter Contract Address: ")
contract_address = Web3.to_checksum_address(contract_address)

# Connect to contract
simple_storage = w3.eth.contract(
    address=contract_address,
    abi=abi
)

# Read current value
stored_value = simple_storage.functions.retrieve().call()
print("Current Stored Value:", stored_value)

# Enter new value
new_value = int(input("Enter new number to store: "))

# Ganache account
account = w3.eth.accounts[0]

# Send transaction
tx_hash = simple_storage.functions.store(new_value).transact({
    "from": account
})

print("Transaction Sent:", tx_hash.hex())

# Wait for transaction confirmation
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Transaction Confirmed!")
print("Block Number:", receipt.blockNumber)

# Read updated value
updated_value = simple_storage.functions.retrieve().call()

print("Updated Stored Value:", updated_value)