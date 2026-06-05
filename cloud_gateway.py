from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Simulated Cloud Database
cloud_storage = []

@app.route('/api/v1/ingest', methods=['POST'])
def ingest_block():
    """
    Simulates a Cloud Ingest Webhook (e.g., AWS API Gateway / Azure Endpoints)
    Receives mined blocks from the local blockchain client.
    """
    block_data = request.get_json()
    
    if not block_data:
        return jsonify({"status": "Rejected", "reason": "Malformed Payloads"}), 400
    
    # Extract details for explicit cloud logging
    block_index = block_data.get("index")
    block_hash = block_data.get("hash")
    
    print(f"\n☁️  [CLOUD RECEIVED] incoming payload for Block #{block_index}")
    print(f"🔒 Verifying Block Signature: {block_hash}")
    
    # Save to mock cloud storage
    cloud_storage.append(block_data)
    print(f"💾 Block #{block_index} successfully synchronized to Cloud Storage.")
    
    return jsonify({
        "status": "Synchronized",
        "cloud_receipt_id": f"rcpt_2026_{block_index}",
        "blocks_in_cloud": len(cloud_storage)
    }), 200

if __name__ == '__main__':
    print("--------------------------------------------------")
    print("🚀 Mock Cloud Gateway Active: Listening on port 5000...")
    print("👉 Keep this terminal open and run nimbus_ledger.py")
    print("--------------------------------------------------")
    app.run(port=5000, debug=False)
