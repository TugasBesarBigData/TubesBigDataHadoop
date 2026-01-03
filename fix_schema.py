import mysql.connector

config = {
  'user': 'avnadmin',
  'password': 'ISIPASSWORDAIVEN',
  'host': 'mysql-3e3aea7e-najlapritia-11ce.k.aivencloud.com',
  'port': 10407,
  'database': 'bigdata_fathya',
  'ssl_disabled': False 
}

print("🚀 Sedang menghubungkan ke MySQL Aiven...")
try:
    conn = mysql.connector.connect(**config)
    cursor = conn.cursor()

    # PERINTAH SAKTI: Ubah ukuran kolom jadi 100 karakter
    sql = "ALTER TABLE fraud_predictions_stream MODIFY country VARCHAR(100);"

    cursor.execute(sql)

except Exception as e:
    print(f"❌ ERROR: {e}")
finally:
    if 'conn' in locals() and conn.is_connected():
        conn.close()