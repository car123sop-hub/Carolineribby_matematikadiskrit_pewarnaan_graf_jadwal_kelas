# Penjadwalan ujian tanpa bentrok dengan pewarnaan graf Welch-Powell - Matematika Diskrit
# simpul = mata kuliah, sisi = ada mahasiswa yang sama (tidak boleh satu sesi); data contoh
konflik = {
    "ALPRO": ["MD", "PTI", "KBD", "SO"],
    "SO":    ["ALPRO", "KBD", "AGM"],
    "MD":    ["ALPRO", "PTI"],
    "PTI":   ["ALPRO", "MD"],
    "KBD":   ["ALPRO", "SO"],
    "AGM":   ["SO"],
}
# ALPRO=Algoritma Pemrograman, SO=Sistem Operasi, MD=Matematika Diskrit,
# PTI=Pengantar Teknologi Informasi, KBD=Konsep Basis Data, AGM=Agama

def welch_powell(g):
    urut = sorted(g, key=lambda v: len(g[v]), reverse=True)  # derajat menurun
    warna = {}
    k = 0
    for v in urut:
        if v in warna:
            continue
        k += 1
        warna[v] = k
        for u in urut:
            if u not in warna and all(warna.get(x) != k for x in g[u]):
                warna[u] = k
    return warna

hasil = welch_powell(konflik)
print("Urutan derajat:", sorted(konflik, key=lambda v: len(konflik[v]), reverse=True))
for sesi in sorted(set(hasil.values())):
    print(f"Sesi {sesi}:", [m for m, w in hasil.items() if w == sesi])
print("Jumlah sesi minimum (bilangan kromatik):", max(hasil.values()))
