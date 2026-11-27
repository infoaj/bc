import json
from web3 import Web3

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    print("Blockchain connection failed!")
    exit()

print("Connected to Ganache!")

# Account 0 from Ganache
private_key = "0x8b06db27f33ff0e1c1bd9fac8b5176a2aca69b65ece056afd833fd97b4a22632"

account = w3.eth.account.from_key(private_key)
wallet_address = account.address

print("Wallet:", wallet_address)

# Load ABI and Bytecode
with open("compiled.json", "r") as file:
    compiled_data = json.load(file)

abi = compiled_data["abi"]
bytecode = compiled_data["bytecode"]

# Create contract
contract = w3.eth.contract(abi=abi, bytecode=bytecode)

# Build deployment transaction
transaction = contract.constructor().build_transaction({
    "from": wallet_address,
    "nonce": w3.eth.get_transaction_count(wallet_address),
    "chainId": w3.eth.chain_id,
    "gas": 3000000,
    "gasPrice": w3.eth.gas_price
})

# Sign transaction
signed_transaction = w3.eth.account.sign_transaction(
    transaction,
    private_key
)

# Send transaction
tx_hash = w3.eth.send_raw_transaction(signed_transaction.raw_transaction)

print("Transaction sent!")
print("Transaction Hash:", tx_hash.hex())

# Wait for transaction receipt
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("Contract deployed successfully!")
print("Contract Address:", receipt.contractAddress)
print("Block Number:", receipt.blockNumber)