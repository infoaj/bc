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
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── compiled_code.json (generated)
```

## Prerequisites
Install Python 3, Git, and Ganache.

## 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Python-Web3-Deploy
```

## 2. Create a virtual environment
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

## 3. Install dependencies
```bash
pip install -r requirements.txt
```

## 4. Start Ganache
Start a local Ganache blockchain. The typical RPC URL is:
`http://127.0.0.1:7545`

Copy the private key of a Ganache test account (with test ETH).

## 5. Configure environment variables
### macOS / Linux
```bash
cp .env.example .env
```
### Windows
```bash
copy .env.example .env
```
Edit `.env` and enter your Ganache RPC URL and test account private key.

## 6. Deploy
Ensure Ganache is running and `.env` is configured, then:
```bash
python deploy.py
```

The script reads and compiles the Solidity source, saves ABI and bytecode, connects to Ganache, signs and sends the deployment transaction, waits for confirmation, and verifies the stored value.

## Expected output
The terminal should report successful compilation, blockchain connection, transaction confirmation, contract address, and the stored value (initially `100`). Exact transaction details will differ.

## 7. Deactivate virtual environment
```bash
deactivate
```

## Security note
Use only local test keys. Never commit your real wallet private key or your `.env` file to GitHub.
