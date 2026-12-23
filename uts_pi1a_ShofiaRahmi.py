# Ujian Tengah Semester Pendidikan Informatika 1A (Araya Bakery)
print("========== Selamat Datang di ==========")
print("           ~`Araya Bakery`~            ")
print("    Kasir: Shofia Rahmi (260305014)    ")
pembeli = input("Nama Pembeli  : ")
h1, q1 = float(input("Harga Birthday Cake (Rp)  : ")),  int(input("Jumlah Birthday Cake:  "))
h2, q2 = float(input("Harga Pastry (Rp)  :")), int(input("Jumlah Pastry:  "))
status_member = input("Member? (ya/tidak)  :  ").strip().lower() == "ya"
bayar = float(input("Uang Tunai (Rp)  : "))

Birthday_Cake = h1 * q1
Pastry = h2 * q2
subtotal = (h1 * q1) + (h2 * q2)
pajak_ppn = subtotal * 0.11
total = round(subtotal + pajak_ppn)

dapat_voucher = (total >= 100000) and status_member
kembalian = int(bayar - total)

uang_150000 = kembalian // 50000;  s = kembalian % 50000
uang_120000 = s // 20000;          s = s % 20000
uang_110000 = s // 10000;          s = s % 10000
uang_15000  = s // 5000;           s = s % 5000
uang_11000  = s // 1000;           s = s % 1000

print(f"\nSubtotal: Rp{subtotal:,.0f} | PPN 11%: Rp{pajak_ppn:,.0f} | Total: Rp{total:,.0f}")
print(f"Pembeli : {pembeli} | Dapat Voucher: {dapat_voucher}")
print(f"Kembalian : Rp{kembalian:,.0f} -> 50rb: {150000}, 20rb: {120000}, 10rb: {110000}, 5rb: {15000}, 1rb: {11000}, sisa:Rp{s}")

print("      Terima Kasih Telah Berbelanja      ")