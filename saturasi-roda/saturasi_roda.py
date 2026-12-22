
# Program Saturasi Roda Robot
# Nama : Akbar
# NIM  : 422240100

def saturasi_roda(kiri, kanan, batas_maks):
    # Mencari kecepatan roda terbesar
    kecepatan_terbesar = max(abs(kiri), abs(kanan))

    # Memeriksa apakah kecepatan melebihi batas
    if kecepatan_terbesar > batas_maks:
        faktor = batas_maks / kecepatan_terbesar

        kiri = kiri * faktor
        kanan = kanan * faktor

        status = "Saturasi aktif"
    else:
        status = "Kecepatan normal"

    return kiri, kanan, status


def main():
    print("=== PROGRAM SATURASI RODA ROBOT ===")

    try:
        kiri = float(input("Kecepatan roda kiri (RPM): "))
        kanan = float(input("Kecepatan roda kanan (RPM): "))
        batas = float(input("Batas maksimum motor (RPM): "))

        if batas <= 0:
            print("Batas maksimum harus lebih dari 0!")
            return

        hasil_kiri, hasil_kanan, status = saturasi_roda(
            kiri, kanan, batas
        )

        print("\n=== HASIL SATURASI ===")
        print(f"Input roda kiri  : {kiri:.2f} RPM")
        print(f"Input roda kanan : {kanan:.2f} RPM")
        print(f"Roda kiri akhir  : {hasil_kiri:.2f} RPM")
        print(f"Roda kanan akhir : {hasil_kanan:.2f} RPM")
        print(f"Status           : {status}")

    except ValueError:
        print("Masukkan angka yang valid!")


if __name__ == "__main__":
    main()
