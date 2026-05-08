from solcx import compile_standard
import json
from solcx import install_solc
from web3 import Web3
install_solc('0.8.0')


with open("./SimpleStorage.sol", "r") as file:
    simple_storage_file = file.read()
compiled_sol = compile_standard(
    {
        "language": "Solidity",
        "sources": {
            "SimpleStorage.sol": {
                "content": simple_storage_file
            }
        },
        "settings": {
            "outputSelection": {
                "*": {
                    "*": [
                        "abi",
                        "metadata",
                        "evm.bytecode",
                        "evm.sourceMap"
                    ]
                }
            },
        },
    },
    solc_version="0.8.0" 
)

with open("compiled_code.json", "w") as file:
    json.dump(compiled_sol, file)

    #get bytecode

bytecode = compiled_sol["contracts"]["SimpleStorage.sol"]["SimpleStorage"]["evm"]["bytecode"]["object"]

#get abi
abi = compiled_sol["contracts"]["SimpleStorage.sol"]["SimpleStorage"]["abi"]

#for connecting to ganache
w3= Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
chain_id = 1337
my_address = "0x90F8bf6A479f320ead074411a4B0e7944Ea8c9C1"
private_key = "0x4f3edf983ac636a65a842ce7c78d9aa706d3b113bce9c46f30d7d21715b23b1d"

SimpleStorage = w3.eth.contract(abi=abi, bytecode=bytecode)
#get latest transaction
nonce = w3.eth.get_transaction_count(my_address)
print(nonce)
transaction = SimpleStorage.constructor().build_transaction({
    "chainId": chain_id,
    "from": my_address,
    "nonce": nonce
})

signed_txn = w3.eth.account.sign_transaction(transaction, private_key=private_key)
print("Deploying Contract...")
tx_hash = w3.eth.send_raw_transaction(signed_txn.raw_transaction)
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
print("deployed!")
#Working w contract, you need:
#contract address
#contract abi
simple_storage = w3.eth.contract(address=tx_receipt.contractAddress, abi=abi)
#Call => Stimulate making the call and getting the return value
#Transact => Actually make state change
print(simple_storage.functions.retrieve().call())
print("Updating Contract...")
nonce = w3.eth.get_transaction_count(my_address)
store_transaction = simple_storage.functions.store(5).build_transaction({
    "chainId": chain_id,
    "from": my_address,
    "nonce": nonce
})
signed_store_txn = w3.eth.account.sign_transaction(
    store_transaction, private_key = private_key
)
send_store_tx = w3.eth.send_raw_transaction(signed_store_txn.raw_transaction)
tx_receipt =  w3.eth.wait_for_transaction_receipt(send_store_tx)
print("Updated!!")
print(simple_storage.functions.retrieve().call()) 


