# Atribut opsional untuk metadata
TASK_NAME = "Kalkulator Diskon + Pajak"
DESCRIPTION = "Menghitung harga akhir setelah diskon dan ditambah pajak 10%"

def run(harga_asli, persen_diskon):
    # 1. Hitung harga setelah diskon
    harga_setelah_diskon = harga_asli - (harga_asli * persen_diskon / 100)
    
    # 2. Hitung pajak (10% dari harga setelah diskon)
    pajak = harga_setelah_diskon * 0.10
    
    # 3. Hasil akhir adalah harga setelah diskon ditambah pajak
    total_akhir = harga_setelah_diskon + pajak
    
    return total_akhir
