XY = 1
D = [{"Nama":"One Ok Rock" , "Agency":"United Talent Agency (UTA)" , "asalnegara":"jepang", "biaya":150000 , "hitsingle":"Stand Out Fit", "durasi":XY+1},
{"Nama":"Stray Kids" , "Agency":"JYP Entertainment" , "asalnegara":"korea selatan", "biaya":400000 , "hitsingle":"maniac", "durasi":XY+2},
{"Nama":".Feast" , "Agency":"Rusa Record" , "asalnegara":"Indonesia", "biaya":10000 , "hitsingle":"Peradaban", "durasi":XY+3},
{"Nama":"One Direction (Reborn)" , "Agency":"Syco Music" , "asalnegara":"Inggris", "biaya":1500000 , "hitsingle":"What Make You Beautiful", "durasi":XY+2},
{"Nama":"Kendrick Lamar" , "Agency":"Wassarman Music" , "asalnegara":"USA", "biaya":750000 , "hitsingle":"Humble", "durasi":XY+1}]
#ini komentar
while True :
    print("1. Menampilkan daftar artis & band awal")
    print("2. Menambahkan artis atau band baru ke daftar")
    print("3. Menghapus artis atau band dari daftar")
    print("4. Mengubah Fee Biaya Tampil atau durasi kontrak artis tertentu")
    print("5. Menghitung total estimasi biaya kontrak.")
    print("6. Menghitung rata-rata Fee dari seluruh artis.")
    print("7. Hitung pendapatan bersih setelah pajak")
    print("8. Menampilkan daftar artis & band setelah dilakukan perubahan.")
    print("9. Keluar")
    print("\n")
    pil = int(input("ingin memilih menu yang mana: "))
    if pil == 1:
        print("Daftar artis dan band ")
        b=0
        for i in (D):
            print("Artis ke-",b+1,":", i)
            b = b+1
        print(" ")

    elif pil == 2:
        print("\n")
        Nama = input("masukkan nama artis: ")
        Agency = input("masukkan nama agency: ")
        asalnegara = input("masukkan asal negara: ")
        biaya = input("masukkan biaya: ")
        biaya = int(biaya)
        hitsingle = input("masukkan hit single: ")
        durasi = input("masukkan durasi= :")
        durasi = int(durasi)
        D.append({"Nama":Nama, "Agency":Agency , "asalnegara":asalnegara, "biaya":biaya , "hitsingle":hitsingle, "durasi":durasi})
        print("Data berhasil ditambahkan\n")
                
    elif pil == 3:            
        b=0
        for i in (D):
            print("Artis ke-",b+1,":", i)
            b= b+1
        pil22= int(input("\nPilih artis ke berapa yang ingin dihapus dari list(1,2,3,dst): "))
        del D[pil22-1]
        print("Data berhasil dihapus\n")
        
    elif pil == 4 :        
        pil33 = input("Ingin mengubah Fee atau Durasi?(fee/durasi): ").lower()
        if pil33 == "fee" :
            b = 0
            for i in (D):
                print("Artis ke-",b+1,":", i)
                b += 1
            pil31 = int(input("Pilih artis ke berapa yang ingin diubah: "))
            Fee = int(input("Masukkan Fee: "))
            D[pil31-1]["biaya"] = Fee
            print("Data berhasil diubah\n")

        elif pil33 == "durasi" :
            b = 0
            for i in (D):
                print("Artis ke-",b+1,":", i)
                b += 1
            pil31 = int(input("Pilih artis ke berapa yang ingin diubah: "))
            Durasi = int(input("Masukkan Durasi: "))
            D[pil31-1]["durasi"] = Durasi
            print("Data berhasil diubah\n")

    elif pil == 5 :                
        totalbiaya = 0
        for i in D :
            totalbiaya += i["biaya"] * i["durasi"]
        print("Total biaya semua artis adalah :", totalbiaya,"\n")

    elif pil == 6:
        totalfee = 0
        for i in D:
            totalfee += i["biaya"]
        ratarata = totalfee / len(D)
        print("Rata rata Fee dari seluruh Artis adalah :", ratarata,"\n")

    elif pil == 7:
        for i in D :
            if i["Nama"] == "indonesia" :
                p = 8/100
            else :
                p = 18/100
            pendart = i["biaya"]*i["durasi"]
            pendbersih = pendart - (pendart*p)
            print("Pendapatan", i["Nama"], "sebesar :", pendbersih,"\n")

    elif pil == 8:
        print("\nDaftar Artis dan Band Terbaru")
        b = 0
        for i in (D):
            print("Artis ke-",b+1,":", i)
            b += 1
    elif pil == 9:
        break
    else :
        continue


