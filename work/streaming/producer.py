import json
import time
import random
import uuid
from kafka import KafkaProducer

# --- KONFIGURASI ---
KAFKA_TOPIC = "transactions"
BOOTSTRAP_SERVERS = "localhost:9092"

# Inisialisasi Producer
producer = KafkaProducer(
    bootstrap_servers=BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# --- DATABASE LIST (Data Dummy untuk diacak) ---
PAYMENT_METHODS = ["Credit Card", "Debit Card", "PayPal", "Digital Wallet", "UPI", "Net Banking"]
COUNTRIES = ["Indonesia", "USA", "Singapore", "Malaysia", "UK", "Japan", "Brazil", "India"]
BANKS = ["Bank A", "Bank B", "Bank C", "Bank D"]

def generate_dummy_transaction():
    """Fungsi ini membuat 1 data transaksi palsu mirip Mockaroo"""
    return {
        "transaction_id": str(uuid.uuid4()), # ID unik acak
        "amount": round(random.uniform(10.0, 500.0), 2), # Angka desimal acak 10-500
        "user_recent_failures": random.choices([0, 1, 2, 3, 4, 5], weights=[70, 15, 5, 5, 3, 2])[0],
        "hour_of_day": random.randint(0, 23),
        "payment_method": random.choice(PAYMENT_METHODS),
        "country": random.choice(COUNTRIES),
        "issuing_bank": random.choice(BANKS),
        "transaction_success": random.choices([0, 1], weights=[10, 90])[0], # 10% peluang gagal (Fraud)
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

print("🚀 EMERGENCY MODE: Local Data Generator Berjalan (Unlimited)...")
print("Data akan dikirim ke Kafka setiap 2 detik.")

try:
    while True:
        # 1. Generate Data Lokal
        event = generate_dummy_transaction()
        
        # 2. Kirim ke Kafka
        producer.send(KAFKA_TOPIC, event)
        print(f"Sent: {event['transaction_id']} | Amount: {event['amount']}")
        
        # 3. Jeda waktu (Agar dashboard terlihat bergerak natural)
        time.sleep(2)

except KeyboardInterrupt:
    print("\n🛑 Generator dihentikan.")