import tkinter as tk
from tkinter import messagebox
import pyautogui
import time
import threading

class KoordinatAlici:
    def __init__(self, root):
        self.root = root
        self.root.title("Koordinat Toplayıcı")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # Değişkenler
        self.x1 = self.y1 = self.x2 = self.y2 = None
        self.kayit_aktif = False
        self.adim = 0  # 0: başlangıç, 1: birinci koordinat, 2: ikinci koordinat
        
        # Arayüz elemanları
        self.baslik_label = tk.Label(root, text="Koordinat Toplayıcı", font=("Arial", 16, "bold"))
        self.baslik_label.pack(pady=10)
        
        self.durum_label = tk.Label(root, text="Başlamak için 'Başlat' butonuna tıklayın", font=("Arial", 10))
        self.durum_label.pack(pady=5)
        
        # Koordinat gösterimi için çerçeve
        self.koordinat_frame = tk.Frame(root, bg="#f0f0f0", relief=tk.GROOVE, bd=2)
        self.koordinat_frame.pack(pady=10, padx=20, fill=tk.X)
        
        self.birinci_label = tk.Label(self.koordinat_frame, text="1. Koordinat: Bekleniyor...", 
                                     font=("Arial", 11), bg="#f0f0f0")
        self.birinci_label.pack(pady=5)
        
        self.ikinci_label = tk.Label(self.koordinat_frame, text="2. Koordinat: Bekleniyor...", 
                                    font=("Arial", 11), bg="#f0f0f0")
        self.ikinci_label.pack(pady=5)
        
        # Butonlar
        self.button_frame = tk.Frame(root)
        self.button_frame.pack(pady=15)
        
        self.baslat_buton = tk.Button(self.button_frame, text="Başlat", command=self.baslat, 
                                     bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), 
                                     width=12, height=2)
        self.baslat_buton.pack(side=tk.LEFT, padx=5)
        
        self.sifirla_buton = tk.Button(self.button_frame, text="Sıfırla", command=self.sifirla, 
                                      bg="#f44336", fg="white", font=("Arial", 10, "bold"), 
                                      width=12, height=2)
        self.sifirla_buton.pack(side=tk.LEFT, padx=5)
        
        self.kopyala_buton = tk.Button(self.button_frame, text="Kopyala", command=self.kopyala, 
                                      bg="#2196F3", fg="white", font=("Arial", 10, "bold"), 
                                      width=12, height=2)
        self.kopyala_buton.pack(side=tk.LEFT, padx=5)
        
        # Durum çubuğu
        self.durum_cubugu = tk.Label(root, text="Hazır", relief=tk.SUNKEN, anchor=tk.W, 
                                     font=("Arial", 9), bg="#e0e0e0")
        self.durum_cubugu.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Geri sayım göstergesi
        self.sayac_label = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="blue")
        self.sayac_label.pack(pady=5)
        
    def baslat(self):
        if self.kayit_aktif:
            return
        
        if self.adim == 0:
            self.adim = 1
            self.durum_label.config(text="Fareyi 1. hedefe götürün, 5 saniye içinde alınacak...")
            self.baslat_buton.config(state=tk.DISABLED, bg="#cccccc")
            self.kayit_aktif = True
            self.sayac_label.config(text="5")
            threading.Thread(target=self.geri_sayim_ve_kayit, args=(1,), daemon=True).start()
        elif self.adim == 1:
            self.adim = 2
            self.durum_label.config(text="Fareyi 2. hedefe götürün, 5 saniye içinde alınacak...")
            self.baslat_buton.config(state=tk.DISABLED, bg="#cccccc")
            self.kayit_aktif = True
            self.sayac_label.config(text="5")
            threading.Thread(target=self.geri_sayim_ve_kayit, args=(2,), daemon=True).start()
        else:
            messagebox.showinfo("Bilgi", "Tüm koordinatlar zaten alındı!")
    
    def geri_sayim_ve_kayit(self, adim):
        for i in range(5, 0, -1):
            if not self.kayit_aktif:
                return
            self.root.after(0, self.guncelle_sayac, str(i))
            time.sleep(1)
        
        if not self.kayit_aktif:
            return
        
        x, y = pyautogui.position()
        self.root.after(0, self.kaydet_koordinat, adim, x, y)
    
    def guncelle_sayac(self, deger):
        self.sayac_label.config(text=deger)
    
    def kaydet_koordinat(self, adim, x, y):
        if adim == 1:
            self.x1, self.y1 = x, y
            self.birinci_label.config(text=f"1. Koordinat: ({x}, {y})")
            self.durum_label.config(text=f"1. koordinat kaydedildi: ({x}, {y})")
            self.durum_cubugu.config(text=f"1. koordinat alındı: ({x}, {y})")
            self.adim = 1
            self.kayit_aktif = False
            self.baslat_buton.config(state=tk.NORMAL, bg="#4CAF50")
            self.sayac_label.config(text="✓")
            
            # Otomatik olarak ikinci adıma geç
            self.root.after(1000, self.baslat)
            
        elif adim == 2:
            self.x2, self.y2 = x, y
            self.ikinci_label.config(text=f"2. Koordinat: ({x}, {y})")
            self.durum_label.config(text=f"2. koordinat kaydedildi: ({x}, {y})")
            self.durum_cubugu.config(text=f"2. koordinat alındı: ({x}, {y})")
            self.adim = 2
            self.kayit_aktif = False
            self.baslat_buton.config(state=tk.DISABLED, bg="#cccccc")
            self.sayac_label.config(text="✓")
            
            messagebox.showinfo("Tamamlandı", 
                f"Koordinatlar başarıyla alındı!\n\n"
                f"1. Koordinat: ({self.x1}, {self.y1})\n"
                f"2. Koordinat: ({self.x2}, {self.y2})")
    
    def sifirla(self):
        self.kayit_aktif = False
        self.adim = 0
        self.x1 = self.y1 = self.x2 = self.y2 = None
        
        self.birinci_label.config(text="1. Koordinat: Bekleniyor...")
        self.ikinci_label.config(text="2. Koordinat: Bekleniyor...")
        self.durum_label.config(text="Sıfırlandı. Başlat butonuna tıklayın.")
        self.durum_cubugu.config(text="Sıfırlandı")
        self.sayac_label.config(text="")
        self.baslat_buton.config(state=tk.NORMAL, bg="#4CAF50")
    
    def kopyala(self):
        if self.x1 is None or self.x2 is None:
            messagebox.showwarning("Uyarı", "Önce koordinatları alın!")
            return
        
        metin = f"1. Koordinat: ({self.x1}, {self.y1})\n2. Koordinat: ({self.x2}, {self.y2})"
        self.root.clipboard_clear()
        self.root.clipboard_append(metin)
        self.durum_cubugu.config(text="Koordinatlar panoya kopyalandı!")
        messagebox.showinfo("Başarılı", "Koordinatlar panoya kopyalandı!")

if __name__ == "__main__":
    root = tk.Tk()
    app = KoordinatAlici(root)
    root.mainloop()
