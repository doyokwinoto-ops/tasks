# Atribut opsional untuk metadata
TASK_NAME = "Kalkulator Diskon"
DESCRIPTION = "Menghitung harga akhir setelah diskon"

def run(harga_asli, persen_diskon):
    return harga_asli - (harga_asli * persen_diskon / 100)
