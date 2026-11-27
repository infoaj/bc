from pathlib import Path
import json
import solcx
from solcx import compile_standard
from web3 import Web3
from dotenv import load_dotenv
import os


# 1. Read Solidity File

solidity_file = Path("contracts/SimpleStorage.sol")

with open(solidity_file, "r") as file:
    solidity_code = file.read()

print("Solidity file read successfully!")


# 2. Install Solidity Compiler

solcx.install_solc("0.8.20")

print("Solidity compiler installed!")


# 3. Compile Solidity Code

compiled_solidity = compile_standard(
    {
        "language": "Solidity",
        "sources": {
            "SimpleStorage.sol": {
                "content": solidity_code
            }
        },
        "settings": {
            "evmVersion": "paris",
            "outputSelection": {
                "*": {
                    "*": [
                        "abi",
                        "evm.bytecode"
                    ]
                }
            }
        }
    },
    solc_version="0.8.20"
)

print("Solidity code compiled successfully!")


# 4. Extract Contract Information

contract_data = compiled_solidity["contracts"]["SimpleStorage.sol"]["SimpleStorage"]

abi = contract_data["abi"]
bytecode = contract_data["evm"]["bytecode"]["object"]

print("\nABI:")
print(abi)

print("\nBytecode:")
print(bytecode)


# 5. Save Compiled Code

with open("compiled_code.json", "w") as file:
    json.dump(
        {
            "abi": abi,
            "bytecode": bytecode
        },
        file,
        indent=4
    )

print("\nCompiled code saved successfully!")


# 6. Connect to Blockchain

load_dotenv()

RPC_URL = os.getenv("RPC_URL")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")

w3 = Web3(Web3.HTTPProvider(RPC_URL))

if not w3.is_connected():
    raise Exception("Blockchain connection failed!")

print("\nConnected to Blockchain!")

account = w3.eth.account.from_key(PRIVATE_KEY)

print("Account Address:", account.address)

balance = w3.eth.get_balance(account.address)

print(
    "Account Balance:",
    w3.from_wei(balance, "ether"),
    "ETH"
)


# 7. Create Contract Object

SimpleStorage = w3.eth.contract(
    abi=abi,
    bytecode=bytecode
)

print("\nContract object created successfully!")


# 8. Get Nonce

nonce = w3.eth.get_transaction_count(account.address)

print("Nonce:", nonce)


# 9. Call Constructor

initial_value = 100

constructor = SimpleStorage.constructor(initial_value)

print("\nConstructor called!")


# 10. Build Transaction

transaction = constructor.build_transaction({
    "from": account.address,
    "nonce": nonce,
    "chainId": w3.eth.chain_id,
    "gas": 3000000,
    "gasPrice": w3.eth.gas_price
})

print("\nTransaction built successfully!")


# 11. Sign Transaction

signed_transaction = account.sign_transaction(transaction)

print("\nTransaction signed successfully!")


# 12. Send Transaction

tx_hash = w3.eth.send_raw_transaction(
    signed_transaction.raw_transaction
)

print("\nTransaction sent!")
print("Transaction Hash:", tx_hash.hex())


# 13. Wait for Transaction Receipt


transaction_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

print("\nTransaction confirmed!")

print("Block Number:", transaction_receipt.blockNumber)

print("Contract Address:", transaction_receipt.contractAddress)


# 14. Verify Deployment

deployed_contract = w3.eth.contract(
    address=transaction_receipt.contractAddress,
    abi=abi
)

stored_number = deployed_contract.functions.getNumber().call()

print("\nStored Number:", stored_number)

print("\nContract deployed and verified successfully!")