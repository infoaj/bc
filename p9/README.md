# Python Web3 Smart Contract Deployment

This project demonstrates how to compile, deploy, and interact with a Solidity smart contract using Python, Web3.py, Ganache, and Solidity Compiler.

## Technologies Used

- Python
- Web3.py
- Solidity
- py-solc-x
- Ganache
- python-dotenv

## Project Structure

```text
Python-Web3-Deploy/
├── contracts/
│   └── SimpleStorage.sol
├── deploy.py
├── .gitignore
├── README.md
└── compiled_code.json (generated)
```

## Prerequisites

Install Python 3 and Ganache.

## 1. Create a virtual environment

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

## 2. Install dependencies

Run each command inside the activated virtual environment:

```bash
pip install web3
```

```bash
pip install py-solc-x
```

```bash
pip install python-dotenv
```

## 3. Start Ganache

1. Open Ganache and start your local blockchain.
2. The usual RPC URL is `http://127.0.0.1:7545`.
3. Copy a test account's private key from Ganache. Use only a local test account with test ETH.

## 4. Run the deployment program

Ensure the local blockchain is running and the project's `.env` file has been set up with the RPC URL and Ganache test account private key.

```bash
python deploy.py
```

The program reads the Solidity source, installs Solidity Compiler 0.8.20, compiles the contract, extracts ABI and bytecode, saves the compiled code, connects to Ganache, signs and sends the deployment transaction, waits for confirmation, and verifies the stored value.

## Expected output

The terminal should report successful compilation, blockchain connection, transaction confirmation, contract address, and stored value (initially `100`). Exact transaction details will differ.

## 5. Deactivate the virtual environment

```bash
deactivate
```

## Security note

Use only local test keys. Never upload your real wallet private key or your `.env` file to GitHub.
