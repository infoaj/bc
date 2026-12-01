from solcx import compile_standard, install_solc
from web3 import Web3
import json
from pathlib import Path

# 1. Solidity file read karo
solidity_file = Path("contracts/SimpleStorage.sol")
solidity_code = solidity_file.read_text()

# 2. Solidity compiler install karo
install_solc("0.8.20")

# 3. Solidity compile karo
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

# 4. ABI and Bytecode get karo
contract_data = compiled_solidity["contracts"]["SimpleStorage.sol"]["SimpleStorage"]

abi = contract_data["abi"]
bytecode = contract_data["evm"]["bytecode"]["object"]

# 5. Ganache sathe connect karo
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

if not w3.is_connected():
    print("Ganache connection failed!")
    exit()

print("Connected to Ganache!")
print("Chain ID:", w3.eth.chain_id)

# 6. Account select karo
account = w3.eth.accounts[0]

# 7. Contract create karo
SimpleStorage = w3.eth.contract(
    abi=abi,
    bytecode=bytecode
)

# 8. Contract deploy karo
transaction = SimpleStorage.constructor().transact({
    "from": account
})

# 9. Transaction receipt get karo
receipt = w3.eth.wait_for_transaction_receipt(transaction)

# 10. Contract address get karo
contract_address = receipt.contractAddress

print("Transaction Hash:", receipt.transactionHash.hex())
print("Contract Address:", contract_address)

# 11. ABI save karo
with open("contracts/abi.json", "w") as file:
    json.dump(abi, file, indent=4)

# 12. Contract address save karo
with open("contracts/address.txt", "w") as file:
    file.write(contract_address)

print("ABI saved in contracts/abi.json")
print("Address saved in contracts/address.txt")
print("Contract deployed successfully!")
