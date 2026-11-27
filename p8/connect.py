from web3 import Web3

# Connect to Ganache local blockchain
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# Check connection
if w3.is_connected():
    print("Connected to Blockchain!")

    print("Chain ID:", w3.eth.chain_id)

    accounts = w3.eth.accounts

    print("\nAvailable Accounts:")
    for account in accounts:
        print(account)

else:
    print("Connection Failed!")