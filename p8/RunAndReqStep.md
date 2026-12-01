# Web3.py Simple Storage (Windows)

## Requirements
- Python
- Node.js
- VS Code

## VS Code Extensions
- Python (Microsoft)
- Pylance (Microsoft)
- Solidity (Juan Blanco)
- Black Formatter (Microsoft)
- Prettier - Code Formatter

## Steps

### 1. Open project folder in VS Code

### 2. Create virtual environment
```powershell
python -m venv venv
```
If `python` is not recognized:
```powershell
py -m venv venv
```

### 3. Activate virtual environment

### 4. Install packages
```powershell
python -m pip install --upgrade pip
pip install web3 py-solc-x
pip install web3 py-solc-x black
```

### 5. Install Solidity compiler
```powershell
python -c "from solcx import install_solc; install_solc('0.8.20')"
```

### 6. Install Ganache
```powershell
npm install -g ganache
```

### 0. aavde to j karvu -- Install Prettier for Solidity
```powershell
npm init -y
npm install --save-dev prettier prettier-plugin-solidity
```

Create `.prettierrc.json` in the project folder:
```json
{
  "plugins": ["prettier-plugin-solidity"]
}
```

Format Solidity code:
```powershell
npx prettier --write "*.sol"
```


### 7. Start Ganache
Open another terminal:
```powershell
ganache --server.port 8545 --chain.chainId 1337
```
If needed:
```powershell
npx ganache --server.port 8545 --chain.chainId 1337
```
Keep Ganache running.

### 8. Format Python code with Black
```powershell
.\\venv\\Scripts\\black.exe .
```
Check formatting:
```powershell
.\\venv\\Scripts\\black.exe --check .
```


### 8. Compile contract
```powershell
python deploy.py
```

### 9. Deploy contract
```powershell
python deploy_contract.py
```
Copy the Contract Address printed.

### 10. Interact with contract
```powershell
python interact.py
```
Paste the contract address and enter a number to store.

## Notes
- These steps are for a fresh Windows setup.
- Ganache test accounts/test ETH are only for local testing.
- Never upload real private keys, passwords, or seed phrases to GitHub.
