import hashlib

# ============================================================
#   PROGRAM CEK INTEGRITAS DATA PROFIL PENGGUNA (MD5)
# ============================================================

print("=" * 55)
print("   SISTEM CEK INTEGRITAS DATA PROFIL PENGGUNA")
print("=" * 55)

# ----------------------------------------------------------
# LANGKAH 1: Input data profil awal (data asli / original)
# ----------------------------------------------------------
print("\n[1] Masukkan data profil ASLI pengguna:")

nama_awal    = input("    Nama   : ")
email_awal   = input("    Email  : ")
hp_awal      = input("    No. HP : ")

# ----------------------------------------------------------
# LANGKAH 2: Gabungkan ketiga data, lalu buat hash MD5-nya
# ----------------------------------------------------------

# Menggabungkan data menjadi satu string tunggal
data_awal = nama_awal + email_awal + hp_awal

# Membuat hash MD5 dari data awal
# encode() diperlukan karena hashlib bekerja dengan bytes, bukan string
hash_awal = hashlib.md5(data_awal.encode()).hexdigest()

print("\n[2] Hash MD5 dari data ASLI berhasil dibuat.")
print(f"    Hash Awal : {hash_awal}")

# ----------------------------------------------------------
# LANGKAH 3: Input data profil baru (simulasi perubahan)
# ----------------------------------------------------------
print("\n" + "-" * 55)
print("[3] Masukkan data profil BARU (simulasi verifikasi):")

nama_baru    = input("    Nama   : ")
email_baru   = input("    Email  : ")
hp_baru      = input("    No. HP : ")

# ----------------------------------------------------------
# LANGKAH 4: Buat hash MD5 dari data profil baru
# ----------------------------------------------------------

# Menggabungkan data baru menjadi satu string
data_baru = nama_baru + email_baru + hp_baru

# Membuat hash MD5 dari data baru dengan cara yang sama
hash_baru = hashlib.md5(data_baru.encode()).hexdigest()

print("\n[4] Hash MD5 dari data BARU berhasil dibuat.")

# ----------------------------------------------------------
# LANGKAH 5: Tampilkan perbandingan hash lama dan hash baru
# ----------------------------------------------------------
print("\n" + "=" * 55)
print("   PERBANDINGAN HASH MD5")
print("=" * 55)
print(f"  Hash Awal  : {hash_awal}")
print(f"  Hash Baru  : {hash_baru}")
print("=" * 55)

# ----------------------------------------------------------
# LANGKAH 6: Pengecekan kondisi dan tampilkan status
# ----------------------------------------------------------

if hash_awal == hash_baru:
    # Jika kedua hash identik, data tidak mengalami perubahan
    print("\n  STATUS : ✅ Data VALID / Tidak Berubah")
    print("  Profil pengguna cocok. Integritas data terjaga.")
else:
    # Jika hash berbeda, ada setidaknya satu data yang diubah
    print("\n  STATUS : ⚠️  PERINGATAN: Data Telah Dimodifikasi!")
    print("  Profil pengguna tidak cocok. Kemungkinan ada perubahan data.")

print("=" * 55)

