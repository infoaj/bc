import json
from solcx import compile_source, install_solc

install_solc("0.8.20")

with open("SimpleStorage.sol", "r") as file:
    source_code = file.read()

compiled_solidity = compile_source(
    source_code,
    output_values=["abi", "bin"],
    solc_version="0.8.20"
)

contract_id, contract_interface = compiled_solidity.popitem()

abi = contract_interface["abi"]
bytecode = contract_interface["bin"]

data = {
    "abi": abi,
    "bytecode": bytecode
}

with open("compiled.json", "w") as file:
    json.dump(data, file, indent=4)

print("Compilation successful!")
print("ABI and Bytecode saved in compiled.json")