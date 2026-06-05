# NimbusLedger-IoT

A cloud-connected blockchain prototype in Python that logs data packets and synchronizes verified block states with an API Gateway. This project demonstrates data integrity filtering before cloud ingestion.

## 🚀 Key Features
* **Proof-of-Work (PoW):** Custom consensus mechanism mining blocks using SHA-256 encryption.
* **Decoupled Architecture:** Separate microservices for the core blockchain ledger and the cloud receiver gateway.
* **RESTful Cloud Synchronization:** Transmits successfully mined blocks over local HTTP POST requests to simulate real-world IoT cloud pipelines.

## 🛠️ Tech Stack & Concepts
* **Language:** Python 3.x
* **Libraries:** `hashlib`, `requests`, `Flask` (for mock cloud API)
* **Concepts:** RESTful APIs, Cryptographic Ledgers, Dynamic Microservices.

## 📦 How to Run

1. Clone the repository and install dependencies:
   ```bash
   git clone [https://github.com/preetimitrakol2000-ctrl/NimbusLedger-IoT.git](https://github.com/preetimitrakol2000-ctrl/NimbusLedger-IoT.git)
   pip install flask requests
