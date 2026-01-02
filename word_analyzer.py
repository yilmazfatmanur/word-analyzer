kelime = input("bir kelime giriniz: ").strip().lower()
if kelime == "":
    print("Boş giriş yaptınız.", kelime)
else:
    uzunluk = len(kelime)

    sesli_harfler = "aeıiuüoö"
    sesli_sayisi = 0

    for harf in kelime:
        if harf in sesli_harfler:
            sesli_sayisi+=1
    
    sessiz_sayisi = uzunluk - sesli_sayisi

    print("Kelime: ", kelime)
    print("Uzunluk: ", uzunluk)
    print("Sesli Harf Sayısı: ", sesli_sayisi)
    print("Sessiz Harf Sayısı: " , sessiz_sayisi)
    

    harf_sayilari = {}

    for harf in kelime:
        if harf.isalpha():
            if harf in harf_sayilari:
                harf_sayilari[harf] += 1
            else:
                harf_sayilari[harf] = 1
    
    en_cok_gecen_harf = max(harf_sayilari, key=harf_sayilari.get)

    print("En çok geçen harf: ", en_cok_gecen_harf)
    print("Tekrar sayısı: ",harf_sayilari[en_cok_gecen_harf])
