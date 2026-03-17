import time
import os

def bersihkan():
    """Membersihkan layar terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilkan_papan(papan, n, status=""):
    """Menampilkan kondisi papan catur."""
    kolom_label = "  " + "  ".join([chr(65 + i) for i in range(n)])
    print(kolom_label)
    print("  +" + "---+" * n)
    for baris in range(n):
        line = f"{n - baris} |"
        for kolom in range(n):
            cell = papan[baris][kolom]
            line += f" {'Q' if cell == 'Q' else ' ' } |"
        print(line)
        print("  +" + "---+" * n)
    if status:
        print(f"\n  {status}")
    print()

def aman(papan, baris, kolom, n):
    """Memeriksa apakah aman meletakkan ratu di (baris, kolom)."""
    for i in range(baris):
        if papan[i][kolom] == "Q": return False
    for i, j in zip(range(baris - 1, -1, -1), range(kolom - 1, -1, -1)):
        if papan[i][j] == "Q": return False
    for i, j in zip(range(baris - 1, -1, -1), range(kolom + 1, n)):
        if papan[i][j] == "Q": return False
    return True

def tandai_ancaman(papan, baris, kolom, n):
    """Menandai semua sel yang terancam oleh ratu di (baris, kolom)."""
    for c in range(n):
        if papan[baris][c] == " ":
            papan[baris][c] = "x"
    for r in range(n):
        if papan[r][kolom] == " ":
            papan[r][kolom] = "x"
    for i, j in zip(range(baris + 1, n), range(kolom + 1, n)):
        if papan[i][j] != "Q": papan[i][j] = "x"
    for i, j in zip(range(baris + 1, n), range(kolom - 1, -1, -1)):
        if papan[i][j] != "Q": papan[i][j] = "x"

def solusi_n_ratu(n, visualisasi=True, delay=0.4):
    """Menyelesaikan masalah N-Ratu dengan backtracking dan visualisasi langkah-langkah."""
    papan = [["" for _ in range(n)] for _ in range(n)]
    solusi = []
    langkah = [0]

    def backtrack(baris):
        if baris == n:
            solusi.append([r[:] for r in papan])
            if visualisasi:
                tampilkan_papan(papan, n, status=f"Solusi #{len(solusi)} ditemukan! Total langkah: {langkah[0]}")
                time.sleep(delay * 2)
            return True  

        for kolom in range(n):
            langkah[0] += 1
            if aman(papan, baris, kolom, n):
                papan[baris][kolom] = "Q"
                salinan_papan = [r[:] for r in papan]
                tandai_ancaman(salinan_papan, baris, kolom, n)

                if visualisasi:
                    bersihkan()
                    print(f"N-Ratu Backtracking  (N={n}) | Langkah #{langkah[0]}  | Baris {n - baris}, Kolom {chr(65 + kolom)}")
                    tampilkan_papan(salinan_papan, n, status="Ratu Ditempatkan dengan Aman")
                    time.sleep(delay)

                if backtrack(baris + 1):
                    return True

                papan[baris][kolom] = ""
                if visualisasi:
                    bersihkan()
                    print(f"N-Ratu Backtracking  (N={n}) | Langkah #{langkah[0]}  | Baris {n - baris}, Kolom {chr(65 + kolom)}")
                    tampilkan_papan(papan, n, status="Kembali, coba kolom lain")
                    time.sleep(delay * 0.7)

        return False

    backtrack(0)
    return solusi, langkah[0]

def utama():
    print("\nMasalah N-Ratu - Backtracking\n")

    try:
        n = int(input("Masukkan nilai (1-12 SAJA!): "))
        if n < 1 or n > 12:
            print("N harus antara 1-12.")
            return
    except ValueError:
        print("Input tidak valid.")
        return

    try:
        delay = float(input("Kecepatan animasi (0.X) X=angka ") or "0.3")
    except ValueError:
        delay = 0.3

    print(f"\nMencari solusi untuk {n}-Ratu...\n")
    time.sleep(1)

    mulai = time.time()
    solusi, total_langkah = solusi_n_ratu(n, visualisasi=True, delay=delay)
    selesai = time.time() - mulai

    bersihkan()
    print(f"HASIL AKHIR: N-Ratu (N={n})\n")
    if solusi:
        print(f"Solusi pertama ditemukan!")
        print(f"   Total langkah: {total_langkah}")
        print(f"   Waktu eksekusi: {selesai:.3f} detik\n")
        print("Posisi Ratu (baris dari bawah → kolom):")
        sol = solusi[0]
        for baris in range(n):
            for kolom in range(n):
                if sol[baris][kolom] == "Q":
                    print(f"   Baris {n - baris} → Kolom {chr(65 + kolom)}")
        tampilkan_papan(sol, n, status="Solusi Final")
    else:
        print("Tidak ada solusi untuk N={n}")

if __name__ == "__main__":
    utama()