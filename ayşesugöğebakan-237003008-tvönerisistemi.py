# Televizyon kategorilerini seçtirecek liste
tv_kategori = ["belgesel", "haber", "film/dizi","çocuk", "yarışma", "eğitim", "Müzik"]

# her kategori için yayınlanacak/seçilecek kanal listesi
belgesel_kanal = ["national geographic", "discovery channel", "trt belgesel"]
haber_kanal = ["Halk Tv", "NTV", "CNN Türk", "A haber"]
Film_dizi_kanal = ["NOW TV", "Show tv","Star tv", "BBC first", "beIN Series Drama"]
cocuk_kanal = ["trt çocuk", "cartoon network","Disney channel", "Apple Tv", "Nıckelodeon"]
yarisma_kanal = ["TV8", "Teve2", "Kanal D", "CNBC"]
egitim_kanal = ["eba Tv", "Trt Okul"]
muzik_kanal = ["kral radyo", "power FM"]

# seçilen kanal için sonraki aşamada seçilecek yayın akışı/saat ve program listeleri
trtb_saat = ["09:25", "10:20", "10:50","11:45", "12:20", "13:15", "14:10", "14:40"]
trtb_program = ["tehlikenin kıyısında", "doğanın saklı hazineleri", "pantanal Brezilya'nın doğal mucizesi","kronovizör", "kaktüs oteli", "en tehlikeli okul yolları", "tuna boyu günlükleri", "yiyeceğin serüveni"]
# bu kısım trt belgesel kanalı için yayın akışı/prgram ve saatler listesi
halktv_saat = ["07:00", "08:00", "11:00", "13:00", "15:00"]
halktv_program = ["Nevra Öner ile Günaydın Türkiye", "İsmail Küçükkaya İle Yeni bir sabah","Seda selek ile neden ve sonuç", "Buket Güler İle Haber Masası", "Remziye Demirkol ile Manşet 15"]
# bu kısım Halk Tv kanalı için yayın akışı/prgram ve saatler listesi
NOWTV_saat = ["10:45", "12:30", "13:30", "16:30", "20:00"]
NOWTV_program = ["Çağla İle Yeni Bir Gün", "Hudutsuz Sevda","En Hamarat Benim", "Şakir Paşa Ailesi:Mucizeler Ve Skandallar", "Bihter"]
# bu kısım NOW tv kanalı için yayın akışı/prgram ve saatler listesi
trtc_saat = ["11:05", "11:30", "11:45", "11:55", "12:20"]
trtc_program = ["elif ve arkadaşları", "dedektif reptir","trafik tayfa", "maysa ve bulut", "heidi"]
# bu kısım TRT Çocuk kanalı için yayın akışı/prgram ve saatler listesi
TV8_saat = ["10:55", "12:30", "16:00", "20:00"]
TV8_program = ["Survivor Panorama", "İşte Benim Stilim","Zuhal Topal'la Yemekteyiz", "Survivor All Star Gönüllüler"]
# bu kısım TV8 kanalı için yayın akışı/prgram ve saatler listesi
eba_saat = ["09:45", "10:15", "12:15", "12:45", "13:05"]
eba_program = ["Hayat Bilgisi-3 ilkokul", "Matematik-4 ilkokul","sosyal bilgiler-5", "fen bilimleri-6", "Bilim Merkezleri"]
# bu kısım eba tv kanalı için yayın akışı/prgram ve saatler listesi
powerfm_saat = ["07:00", "11:00", "15:00", "17:00", "20:00"]
powerfm_program = ["morning power", "coffe time","chat zone", "geveze show", "friday mix"]
# bu kısım power fm kanalı için yayın akışı/prgram ve saatler listesi

# while döngüsü ile programı en başa alıyoruz
while True:
# kullancıya izlemek istediği alana göre kategoriler gösterilir
    print("İzleyebileceğiniz TV kategorileri:")
# for döngüsü ile tv_kategoriler listesinden kategori değişkenini kullanarak kategoriler sıralanır
    for kategori in tv_kategori:
        print("->"+kategori)

# kullanıcıdan çıkan listeye göre bir kategori seçmesi istenir
    secilen_kategori = input("lütfen bir kategori giriniz:")

# kullanıcının seçtiği kategoriye göre kanal listesi gösterilir
    if secilen_kategori == "belgesel":
        print("İzleyebileceğiniz belgesel kanalları:")
# burada for döngüsü ile kanal değişkenini kullanarak belgesel_kanal adında oluşturduğumuz listedeki kanllar sıralanır
        for kanal in belgesel_kanal:
          print("->"+kanal)
        secilen_kanal = input("bir kanal tercihi yapınız:")
  # secilen_kanal adlı değişkenin "trt belgesel olup olmadığı kontrol edilir"
        if secilen_kanal == "trt belgesel":
            print("İzleyebileceğiniz trt belgesel kanalı yayın akışı")
    # burada bir for döngüsü vardır trtb_saat adli listede kaç tane saat varsa o kadar döner bu döngü
            for i in range(len(trtb_saat)):
                print("->"+trtb_saat[i]+" "+trtb_program[i])
    # kullanıcıdan izlemek istediği programın saatini seçmesi istenir
            secilen_saat = input("bir saat seçin lütfen:")
    # eğer seçilen saat trtb_saat listesinde eşleşiyorsa programa yönleriliyorsunuz yazar
            if secilen_saat in trtb_saat:
                print("programa Yönlendiriliyorsunuz")
                break
    # eşleşen saat bulunamazsa seçilen saat bulunamadı
            else:
                print("seçilen saat bulunamadı")
                continue
        else:
            print("seçilen kanal bulunamadı")
            continue


# kullanıcının tercihi kategori için habere eşit ise
    elif secilen_kategori == "haber":
        print("İzleyebileceğiniz haber kanalları:")
  # for döngüsü ile kanal değişkenini kullanarak haber_kanal adındaki listeden haber kanalları listelenir
        for kanal in haber_kanal:
            print("->"+kanal)
  #kullanıcıdan listeden bir kanal tercihi yapması istenir
        secilen_kanal=input("bir kanal tercihi yapınız:")

  #secilen_kanal adlı değişkenin halk tv olup olmadığı kontrol edilir
        if secilen_kanal=="Halk Tv":
            print("İzleyebileceğiniz Halk Tv kanalı yayın akışı")
    #burada bir for döngüsü vardır halktv_saat adli listede kaç tane saat varsa o kadar döner bu döngü
            for i in range(len(halktv_saat)):
      #burada döngü halktv_saat listesini ve halktv_program listesini kullanıcıya yazdırır
                print("->"+halktv_saat[i]+" "+halktv_program[i])
    #kullanıcıdan istediği programın saatini tercih etmesi istenir
            secilen_saat=input("bir saat seçin lütfen:")
    #eğer seçilen saat halktv_saat listesinde eşleşiyorsa programa yönleriliyorsunuz yazar
            if secilen_saat in halktv_saat:
                print("programa Yönlendiriliyorsunuz")
                break
            else:
                print("seçilen saat bulunamadı")
                continue
        else:
            print("seçilen kanal bulunamadı")
            continue


#kullanıcının tercihi kategori için film/dizi ye eşit ise
    elif secilen_kategori=="film/dizi":
        print("İzleyebileceğiniz film/dizi kanalları:")
  #for döngüsü ile kanal değişkenini kullanarak film_dizi_kanal adındaki listeden film/dizi kanalları listelenir
        for kanal in Film_dizi_kanal:
            print("->"+kanal)
  #kullanıcıdan listeden bir kanal tercihi yapması istenir
        secilen_kanal=input("bir kanal tercihi yapınız:")

  #secilen_kanal adlı değişkenin NOW TV olup olmadığı kontrol edilir
        if secilen_kanal=="NOW TV":
            print("İzleyebileceğiniz NOW TV kanalı yayın akışı")
    #burada bir for döngüsü vardır NOWTV_saat adli listede kaç tane saat varsa o kadar döner bu döngü
            for i in range(len(NOWTV_saat)):
      #burada döngü NOWTV_saat listesini ve NOWTV_program listesini kullanıcıya yazdırır
                print("->"+NOWTV_saat[i]+" "+NOWTV_program[i])
    #kullanıcıdan istediği programın saatini tercih etmesi istenir
            secilen_saat=input("bir saat seçin lütfen:")
    #eğer seçilen saat halktv_saat listesinde eşleşiyorsa programa yönleriliyorsunuz yazar
            if secilen_saat in NOWTV_saat:
                print("programa Yönlendiriliyorsunuz")
                break
            else:
                print("seçilen saat bulunamadı")
                continue
        else:
            print("seçilen kanal bulunamadı")
            continue

  
#kullanıcının tercihi kategori için çocuk eşit ise
    elif secilen_kategori=="çocuk":
        print("İzleyebileceğiniz çocuk kanalları:")
  #for döngüsü ile kanal değişkenini kullanarak cocuk_kanal adındaki listeden cocuk kanalları listelenir
        for kanal in cocuk_kanal:
            print("->"+kanal)
  #kullanıcıdan listeden bir kanal tercihi yapması istenir
        secilen_kanal=input("bir kanal tercihi yapınız:")

  #secilen_kanal adlı değişkenin trt çocuk olup olmadığı kontrol edilir
        if secilen_kanal=="trt çocuk":
            print("İzleyebileceğiniz trt çocuk kanalı yayın akışı")
    #burada bir for döngüsü vardır trtc_saat adli listede kaç tane saat varsa o kadar döner bu döngü
            for i in range(len(trtc_saat)):
      #burada döngü trtc_saat listesini ve trtc_program listesini kullanıcıya yazdırır
                print("->"+trtc_saat[i]+" "+trtc_program[i])
    #kullanıcıdan istediği programın saatini tercih etmesi istenir
            secilen_saat=input("bir saat seçin lütfen:")
    #eğer seçilen saat trtc_saat listesinde eşleşiyorsa programa yönleriliyorsunuz yazar
            if secilen_saat in trtc_saat:
                print("programa Yönlendiriliyorsunuz")
                break
            else:
                print("seçilen saat bulunamadı")
                continue
        else:
            print("seçilen kanal bulunamadı")
            continue

#kullanıcının tercihi kategori için yarışma eşit ise
    elif secilen_kategori=="yarışma":
        print("İzleyebileceğiniz yarışma kanalları:")
  #for döngüsü ile kanal değişkenini kullanarak yarisma_kanal adındaki listeden yarışma kanalları listelenir
        for kanal in yarisma_kanal:
            print("->"+kanal)
  #kullanıcıdan listeden bir kanal tercihi yapması istenir
        secilen_kanal=input("bir kanal tercihi yapınız:")

  #secilen_kanal adlı değişkenin TV8 olup olmadığı kontrol edilir
        if secilen_kanal=="TV8":
            print("İzleyebileceğiniz TV8 kanalı yayın akışı")
    #burada bir for döngüsü vardır TV8_saat adli listede kaç tane saat varsa o kadar döner bu döngü
            for i in range(len(TV8_saat)):
      #burada döngü TV8_saat listesini ve TV8_program listesini kullanıcıya yazdırır
                print("->"+TV8_saat[i]+" "+TV8_program[i])
    #kullanıcıdan istediği programın saatini tercih etmesi istenir
            secilen_saat=input("bir saat seçin lütfen:")
    #eğer seçilen saat TV8_saat listesinde eşleşiyorsa programa yönleriliyorsunuz yazar
            if secilen_saat in TV8_saat:
                print("programa Yönlendiriliyorsunuz")
                break
            else:
                print("seçilen saat bulunamadı")
                continue
        else:
            print("seçilen kanal bulunamadı")
            continue


#kullanıcının tercihi kategori için eğitim eşit ise
    elif secilen_kategori=="eğitim":
        print("İzleyebileceğiniz eğitim kanalları:")
  #for döngüsü ile kanal değişkenini kullanarak egitim_kanal adındaki listeden eğitim kanalları listelenir
        for kanal in egitim_kanal:
            print("->"+kanal)
  #kullanıcıdan listeden bir kanal tercihi yapması istenir
        secilen_kanal=input("bir kanal tercihi yapınız:")

  #secilen_kanal adlı değişkenin eba tv olup olmadığı kontrol edilir
        if secilen_kanal=="eba Tv":
            print("İzleyebileceğiniz eba Tv kanalı yayın akışı")
    #burada bir for döngüsü vardır eba_saat adli listede kaç tane saat varsa o kadar döner bu döngü
            for i in range(len(eba_saat)):
      #burada döngü eba_saat listesini ve eba_program listesini kullanıcıya yazdırır
                print("->"+eba_saat[i]+" "+eba_program[i])
    #kullanıcıdan istediği programın saatini tercih etmesi istenir
            secilen_saat=input("bir saat seçin lütfen:")
    #eğer seçilen saat eba_saat listesinde eşleşiyorsa programa yönleriliyorsunuz yazar
            if secilen_saat in eba_saat:
                print("programa Yönlendiriliyorsunuz")
                break
            else:
                print("seçilen saat bulunamadı")
                continue
        else:
            print("seçilen kanal bulunamadı")
            continue


#kullanıcının tercihi kategori için Müzik eşit ise
    elif secilen_kategori=="Müzik":
        print("İzleyebileceğiniz Müzik kanalları:")
  #for döngüsü ile kanal değişkenini kullanarak muzik_kanal adındaki listeden müzik kanalları listelenir
        for kanal in muzik_kanal:
            print("->"+kanal)
  #kullanıcıdan listeden bir kanal tercihi yapması istenir
        secilen_kanal=input("bir kanal tercihi yapınız:")

  #secilen_kanal adlı değişkenin power FM olup olmadığı kontrol edilir
        if secilen_kanal=="power FM":
            print("İzleyebileceğiniz power FM kanalı yayın akışı")
    #burada bir for döngüsü vardır powerfm_saat adli listede kaç tane saat varsa o kadar döner bu döngü
        for i in range(len(powerfm_saat)):
      #burada döngü powerfm_saat listesini ve powerfm_program listesini kullanıcıya yazdırır
            print("->"+powerfm_saat[i]+" "+powerfm_program[i])
    #kullanıcıdan istediği programın saatini tercih etmesi istenir
            secilen_saat=input("bir saat seçin lütfen:")
    #eğer seçilen saat powerfm_saat listesinde eşleşiyorsa programa yönleriliyorsunuz yazar
            if secilen_saat in powerfm_saat:
                print("programa Yönlendiriliyorsunuz")
                break
            else:
                print("seçilen saat bulunamadı")
                continue
        else:
            print("seçilen kanal bulunamadı")
            continue
    else:
        print("geçersiz bir kategori tericihi yaptınız lütfen tekrar deneyiniz:)")
        continue