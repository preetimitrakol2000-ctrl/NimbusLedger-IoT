# NimbusLedger-IoT

A lightweight, local blockchain implementation in Python designed to securely log data packets and synchronize verified block states with cloud storage. This project demonstrates how blockchain can ensure data integrity before sending metrics to a centralized cloud architecture.

## 🚀 Key Features
* **Proof-of-Work (PoW):** A custom consensus mechanism to mine blocks using SHA-256 encryption.
* **Tamper Evident:** Any alteration in past blocks breaks the hash chain instantly.
* **Cloud Sync Simulation:** Auto-exports verified block headers as JSON payloads to simulate a cloud data pipeline (AWS IoT Core / Mock Cloud Webhook).

## 🛠️ Tech Stack & Concepts
* **Language:** Python 3.x
* **Libraries:** `hashlib`, `time`, `json`, `requests`
* **Concepts:** Cryptographic Hashing, Distributed Ledgers, Cloud Payload Optimization.

## 📦 How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com//preeti.mitra.kol2007//NimbusLedger-IoT.git](https://github.com/preeti.mitra.kol2007/NimbusLedger-IoT.git)
