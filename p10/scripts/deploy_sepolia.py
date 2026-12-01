from web3 import Web3
from solcx import compile_standard, install_solc
from dotenv import load_dotenv
import os
from pathlib import Path

# 1. .env load
load_dotenv()

rpc_url = os.getenv("SEPOLIA_RPC_URL")
private_key = os.getenv("PRIVATE_KEY")

if not rpc_url or not private_key:
    print("RPC URL or Private Key missing in .env")
    exit()

# 2. Connect to Sepolia
w3 = Web3(Web3.HTTPProvider(rpc_url))

if not w3.is_connected():
    print("Connection Failed!")
    exit()

if w3.eth.chain_id != 11155111:
    print("Wrong network! Please connect to Sepolia.")
    exit()

print("Connected to Sepolia!")
print("Chain ID:", w3.eth.chain_id)

# 3. Account from private key
account = w3.eth.account.from_key(private_key)
wallet_address = account.address

print("Wallet Address:", wallet_address)

# 4. Balance check
balance = w3.eth.get_balance(wallet_address)
balance_eth = w3.from_wei(balance, "ether")

print("Wallet Balance:", balance_eth, "ETH")

if balance == 0:
    print("Wallet has no Sepolia ETH!")
    exit()

# 5. Solidity file read
solidity_file = Path("contracts/SimpleStorage.sol")
solidity_code = solidity_file.read_text()

# 6. Compiler install
install_solc("0.8.20")

# 7. Compile Solidity
compiled_solidity = compile_standard(
    {
        "language": "Solidity",
        "sources": {
            "SimpleStorage.sol": {
                "content": solidity_code
            }
        },
        "settings": {
            "outputSelection": {
                "*": {
                    "*": ["abi", "evm.bytecode"]
                }
            }
        }
    },
    solc_version="0.8.20"
)

# 8. ABI and Bytecode
contract_data = compiled_solidity["contracts"]["SimpleStorage.sol"]["SimpleStorage"]

abi = contract_data["abi"]
bytecode = contract_data["evm"]["bytecode"]["object"]

# 9. Contract create
SimpleStorage = w3.eth.contract(
    abi=abi,
    bytecode=bytecode
)

# 10. Build deployment transaction
nonce = w3.eth.get_transaction_count(wallet_address)

transaction = SimpleStorage.constructor().build_transaction({
    "from": wallet_address,
    "nonce": nonce,
    "chainId": 11155111,
    "gas": 3000000,
    "gasPrice": w3.eth.gas_price
})

# 11. Sign transaction
signed_transaction = account.sign_transaction(transaction)

# 12. Send transaction
tx_hash = w3.eth.send_raw_transaction(
    signed_transaction.raw_transaction
)

print("Deployment Transaction:", tx_hash.hex())

# 13. Receipt wait
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

if receipt.status != 1:
    print("Deployment failed!")
    exit()

# 14. Contract address
contract_address = receipt.contractAddress

print("\nContract deployed successfully!")
print("Contract Address:", contract_address)
print("Transaction Hash:", tx_hash.hex())

# 15. Save ABI
with open("contracts/abi.json", "w") as file:
    import json
    json.dump(abi, file, indent=4)

# 16. Save address
with open("contracts/address.txt", "w") as file:
    file.write(contract_address)

print("ABI saved!")
print("Address saved!")