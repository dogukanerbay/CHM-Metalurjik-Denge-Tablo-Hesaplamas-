from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Metalurjik Denge Hesaplamaları")
window.minsize(500,550)
window.config(bg="white")
window.config(pady=30,padx=30)

padx = 5
pady = 5

#Main Label
main_label = Label(window,text="METALURJİK DENGE HESAPLAMALARI",font=("Arial",12,"bold"))
main_label.grid(row=0,column=0,columnspan=2,pady=15)

#Besleme
besleme_miktari_label = Label(window,text="Besleme Miktarı (Kg): ")
besleme_miktari_label.grid(row=1,column=0,padx=padx,pady=pady,sticky=W)

besleme_miktari_entry = Entry(window,width=20)
besleme_miktari_entry.grid(row=1,column=1)

besleme_tenor_label = Label(window,text="Besleme Tenörü (%): ")
besleme_tenor_label.grid(row=2,column=0,padx=padx,pady=pady,sticky=W)

besleme_tenor_entry = Entry(window,width=20)
besleme_tenor_entry.grid(row=2,column=1)


#Konsantre
konsantre_miktari_label = Label(window,text="Konsantre Miktarı (Kg): ")
konsantre_miktari_label.grid(row=3,column=0,padx=padx,pady=pady,sticky=W)

konsantre_miktari_entry = Entry(window,width=20)
konsantre_miktari_entry.grid(row=3,column=1)

konsantre_tenor_label = Label(window,text="Konsantre Tenörü (%): ")
konsantre_tenor_label.grid(row=4,column=0,padx=padx,pady=pady,sticky=W)

konsantre_tenor_entry = Entry(window,width=20)
konsantre_tenor_entry.grid(row=4,column=1)

#Artık
artik_miktari_label = Label(window,text="Artık Miktarı (Kg): ")
artik_miktari_label.grid(row=5,column=0,padx=padx,pady=pady,sticky=W)

artik_miktari_entry = Entry(window,width=20)
artik_miktari_entry.grid(row=5,column=1)

artik_tenoru_label = Label(window,text="Artık Tenoru (%): ")
artik_tenoru_label.grid(row=6,column=0,padx=padx,pady=pady,sticky=W)

artik_tenoru_entry = Entry(window,width=20)
artik_tenoru_entry.grid(row=6,column=1)


#Hesapla
def hesapla():

    try:
        besleme_miktari = float(besleme_miktari_entry.get())
        besleme_tenoru = float(besleme_tenor_entry.get())

        konsantre_miktari = float(konsantre_miktari_entry.get())
        konsantre_tenoru = float(konsantre_tenor_entry.get())

        artik_miktari = float(artik_miktari_entry.get())
        artik_tenoru = float(artik_tenoru_entry.get())

        if besleme_miktari <= 0 or besleme_tenoru <= 0 or konsantre_miktari<= 0 or konsantre_tenoru <= 0 or artik_miktari<=0 or artik_tenoru <= 0:
            messagebox.showinfo("Bilgi","Lütfen 0' dan küçük değer girmeyin.")

        #Kütle Dengesi
        if besleme_miktari != (konsantre_miktari + artik_miktari):
            hesap_besleme_miktari = (konsantre_miktari + artik_miktari)
            hata_beslenen = abs((hesap_besleme_miktari - besleme_miktari)/100)
            kutle_dengesi_sağlandı_mı.config(text=f"Kütle Dengesi Sağlanmadı Hata Payı:%{hata_beslenen:.2f}",fg="red")

        else:
            kutle_dengesi_sağlandı_mı.config(text="Kütle Dengesi Sağlandı",fg="green")

        #Metal Dengesi
        if besleme_miktari*(besleme_tenoru/100) != konsantre_miktari * (konsantre_tenoru/100) + artik_miktari * (artik_tenoru/100):
            hesap_beslenen_metal_miktari = konsantre_miktari * (konsantre_tenoru/100) + artik_miktari * (artik_tenoru/100)
            hata_beslenen_metal_miktari =abs(((besleme_miktari * besleme_tenoru) - (hesap_beslenen_metal_miktari)) /100)
            metal_dengesi_saglandı_mı.config(text=f"Metal Dengesi Sağlanmadı Hata Payı:%{hata_beslenen_metal_miktari:.2f}",fg="red")

        else:
            metal_dengesi_saglandı_mı.config(text="Metal Dengesi Sağlandı",fg="green")

        #Metal Kazanma Verimi
        metal_kazanımı = ( konsantre_miktari * (konsantre_tenoru/100) )/ ( besleme_miktari *(besleme_tenoru /100)) *100
        metal_kazanımı_sonuc.config(text=f"{metal_kazanımı:.2f}")

        # Metal Kaybı
        metal_kaybı = ( artik_miktari * (artik_tenoru/100) )/ ( besleme_miktari *(besleme_tenoru /100)) *100
        metal_kaybı_sonuc.config(text=f"{metal_kaybı:.2f}")

        #Zenginleştirme Oranı
        zenginleştirme_oranı = (besleme_miktari/konsantre_miktari)
        zenginleştirme_oranı_sonuc.config(text=f"{zenginleştirme_oranı:.2f}")

        #Besleme Metal İçeriği
        metal_icerigi_besleme = besleme_miktari*(besleme_tenoru/100)
        metal_icerigi_besleme_sonuc.config(text=f"{metal_icerigi_besleme:.2f}")

        #Konsantre Metal İçeriği
        metal_icerigi_konsantre = konsantre_miktari*(konsantre_tenoru/100)
        metal_icerigi_konsantre_sonuc.config(text=f"{metal_icerigi_konsantre:.2f}")

        #Artık Metal İçeriği
        metal_icerigi_artik = artik_miktari*(artik_tenoru/100)
        metal_icerigi_artik_sonuc.config(text=f"{metal_icerigi_artik:.2f}")

    except (ValueError,ZeroDivisionError):
        messagebox.showinfo("Bilgi", "Lütfen değerleri doğru girin.")
        return


hesapla_button = Button(window,text="Hesapla",command=hesapla)
hesapla_button.grid(row=7, column=0, columnspan=2, pady=15)

#Sonuç

kutle_dengesi_label = Label(window,text="Kütle Dengesi: ")
kutle_dengesi_label.grid(row=8, column=0, sticky=W)

kutle_dengesi_sağlandı_mı= Label(window,text="")
kutle_dengesi_sağlandı_mı.grid(row=8, column=1, sticky=W)

metal_dengesi_label = Label(window,text="Metal Dengesi: ")
metal_dengesi_label.grid(row=9, column=0, sticky=W)

metal_dengesi_saglandı_mı= Label(window,text="")
metal_dengesi_saglandı_mı.grid(row=9, column=1, sticky=W)

metal_kazanımı_label = Label(window,text="Metal Kazanma Verimi (%):")
metal_kazanımı_label.grid(row=10, column=0, sticky=W)

metal_kazanımı_sonuc = Label(window,text="")
metal_kazanımı_sonuc.grid(row=10, column=1, sticky=W)

metal_kaybı_label = Label(window, text="Metal Kaybı (%):")
metal_kaybı_label.grid(row=11, column=0, sticky=W)

metal_kaybı_sonuc = Label(window, text="")
metal_kaybı_sonuc.grid(row=11, column=1, sticky=W)

zenginleştirme_oranı_label = Label(window, text="Zenginleştirme Oranı")
zenginleştirme_oranı_label.grid(row=12, column=0, sticky=W)

zenginleştirme_oranı_sonuc = Label(window,text="")
zenginleştirme_oranı_sonuc.grid(row=12, column=1, sticky=W)

metal_icerigi_besleme_label = Label(window, text="Besleme Metal İçeriği (Kg):")
metal_icerigi_besleme_label.grid(row=13, column=0, sticky=W)

metal_icerigi_besleme_sonuc = Label(window,text="")
metal_icerigi_besleme_sonuc.grid(row=13, column=1, sticky=W)

metal_icerigi_konsantre_label = Label(window, text="Konsantre Metal İçeriği (Kg):")
metal_icerigi_konsantre_label.grid(row=14, column=0, sticky=W)

metal_icerigi_konsantre_sonuc = Label(window,text="")
metal_icerigi_konsantre_sonuc.grid(row=14, column=1, sticky=W)

metal_icerigi_artik_label = Label(window,text="Artık Metal İçeriği (Kg):")
metal_icerigi_artik_label.grid(row=15, column=0, sticky=W)

metal_icerigi_artik_sonuc = Label(window,text="")
metal_icerigi_artik_sonuc.grid(row=15, column=1, sticky=W)

window.mainloop()