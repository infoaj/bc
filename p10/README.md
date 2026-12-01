# Python Web3 Contract (Windows)

## Installations

### 1. Install Python
Download: https://www.python.org/downloads/windows/

During installation, check **Add Python to PATH**.

Check:
```powershell
python --version
```

### 2. Install Node.js and npm
Download the Windows LTS installer: https://nodejs.org/

Check:
```powershell
node --version
npm --version
```

### 3. Install Yarn
Open Command Prompt or PowerShell:
```powershell
npm install --global yarn
```

Check:
```powershell
yarn --version
```

### 4. Install Ganache CLI
```powershell
npm install --global ganache
```

Check:
```powershell
ganache --version
```

## Run the project

### 1. Open the project folder
Open Command Prompt/PowerShell in the project root (the folder containing `contracts` and `scripts`).

### 2. Create a virtual environment
```powershell
python -m venv venv
```

### 3. Activate virtual environment
PowerShell:
```powershell
venv\Scripts\Activate.ps1
```

Command Prompt:
```cmd
venv\Scripts\activate.bat
```

### 4. Install Python libraries
```powershell
pip install web3 py-solc-x python-dotenv
```

### 5. Start Ganache (Terminal 1)
```powershell
ganache
```
Keep this terminal running.

### 6. Deploy contract (Terminal 2)
Open a second terminal in the project folder, activate the virtual environment again, then run:
```powershell
python scripts\deploy.py
```

### 7. Interact with local contract
```powershell
python scripts\interact.py
```

## Sepolia Testnet

### 1. Configure `.env`
Add your Sepolia RPC URL and test-wallet private key:
```dotenv
SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_API_KEY
PRIVATE_KEY=YOUR_TEST_WALLET_PRIVATE_KEY
```

### 2. Check connection
```powershell
python scripts\testnet.py
```

### 3. Deploy to Sepolia
After your wallet has Sepolia test ETH:
```powershell
python scripts\deploy_sepolia.py
```

### 4. Interact with Sepolia contract
```powershell
python scripts\interact_sepolia.py
```

## Security
- Do not commit `.env` to GitHub.
- Never share private keys or seed phrases.
- Use a dedicated test wallet.
