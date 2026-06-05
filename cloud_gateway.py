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
