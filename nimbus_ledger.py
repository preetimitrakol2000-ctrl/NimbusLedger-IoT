import hashlib
import json
import time
import requests

class Block:
    def __init__(self, index, previous_hash, transactions, timestamp=None):
        self.index = index
        self.previous_hash = previous_hash
        self.transactions = transactions
        self.timestamp = timestamp or time.time()
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "previous_hash": self.previous_hash,
            "transactions": self.transactions,
            "timestamp": self.timestamp,
            "nonce": self.nonce
        }, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        print(block_mined_msg(self.index, self.hash))

def block_mined_msg(index, hash_val):
    return f"✨ Block {index} mined successfully! Hash: {hash_val}"

class Blockchain:
    def __init__(self):
        self.chain = []
        self.difficulty = 4  # Requires hash to start with '0000'
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(0, "0", [{"info": "Genesis Block"}])
        self.chain.append(genesis_block)

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        new_block.previous_hash = self.get_latest_block().hash
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)
        self.sync_to_cloud(new_block)

    def sync_to_cloud(self, block):
        """Simulates cloud connectivity by sending block data to a mock endpoint."""
        payload = json.dumps(block.__dict__, sort_keys=True)
        print(f"☁️ Syncing Block {block.index} to Cloud Endpoint...")
        # In a production environment, you would use requests.post("https://your-cloud-api.com", data=payload)
        print("✅ Cloud Sync Complete.\n")
    def sync_to_cloud(self, block):
        """Transmits the block payload over HTTP to the active cloud gateway server."""
        payload = {
            "index": block.index,
            "previous_hash": block.previous_hash,
            "transactions": block.transactions,
            "timestamp": block.timestamp,
            "nonce": block.nonce,
            "hash": block.hash
        }
        
        url = "http://127.0.0.1:5000/api/v1/ingest"
        print(f"☁️  Connecting to Cloud Gateway Endpoint...")
        
        try:
            response = requests.post(url, json=payload, timeout=5)
            if response.status_code == 200:
                server_response = response.json()
                print(f"✅ Cloud Sync Complete. Receipt: {server_response['cloud_receipt_id']}")
            else:
                print(f"⚠️ Cloud server returned an error code: {response.status_code}")
        except requests.exceptions.ConnectionError:
            print("❌ Cloud Sync Failed: Could not connect to cloud_gateway.py. Is it running?")
        print("-" * 50)

# Demonstration of the system
if __name__ == "__main__":
    my_blockchain = Blockchain()
    
    print("🚀 Starting NimbusLedger Data Stream...\n")
    
    my_blockchain.add_block(Block(1, "", [{"sensor_id": "Node_A", "temp": 24.5}]))
    my_blockchain.add_block(Block(2, "", [{"sensor_id": "Node_B", "voltage": 230}]))
