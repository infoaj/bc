from web3 import Web3
import json

# 1. Ganache sathe connect
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    print("Ganache connection failed!")
    exit()

print("Connected to Ganache!")

# 2. Account select
account = w3.eth.accounts[0]

# 3. Contract address read
with open("contracts/address.txt", "r") as file:
    contract_address = file.read().strip()

# 4. ABI read
with open("contracts/abi.json", "r") as file:
    abi = json.load(file)

# 5. Contract sathe connect
contract = w3.eth.contract(
    address=Web3.to_checksum_address(contract_address),
    abi=abi
)

# 6. VIEW FUNCTION - call()
print("\n--- Reading Contract Data ---")

number = contract.functions.getNumber().call()

print("Current Number:", number)

# 7. User pase thi input levu
print("\n--- Updating Contract State ---")

new_number = int(input("Enter a new number: "))

# 8. State update - transact()
tx_hash = contract.functions.setNumber(new_number).transact({
    "from": account
})

# 9. Transaction receipt
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Transaction Hash:", tx_receipt.transactionHash.hex())
print("Transaction Status:", tx_receipt.status)

# 10. Updated value read
updated_number = contract.functions.getNumber().call()

print("\nUpdated Number:", updated_number)