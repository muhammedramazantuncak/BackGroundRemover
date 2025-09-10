from rembg import remove
try:
    input_path = input("Lütfen arka planını silmek istediğiniz resmin dosya yolunu giriniz (kopyaladığınız yolu "" arasında vermeyiniz !!): ")
    output_path = input("Lütfen arka planı silinmiş olan yeni resmin adını kaydetmek istediğiniz biçimde giriniz (örnek:sonuc.png): ")

    with open(input_path, "rb") as i:
        with open(output_path, "wb") as o:
            input_file = i.read()
            output_file = remove(input_file)
            o.write(output_file)
    print(f"Arka plan kaldırma işleminiz başarıyla tamamlandı ve {output_path} adıyla proje dosyanıza kaydedildi :)")
except:
    print("Bir hata meydana geldi \nİşlem tamamlanamadı :( ")