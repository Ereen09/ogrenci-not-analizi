import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

class ÖğrenciNotAnaliz:
    def __init__(self, dosya_yolu):
        self.dosya_yolu = dosya_yolu
        self.df = None
        
    def veriyi_oku(self):
        try:
            # İlk satırı (bozuk başlığı) atla, sütun isimlerini kendin ver ve boşlukları temizle
            self.df = pd.read_csv(
                self.dosya_yolu, 
                sep=',', 
                skiprows=1, 
                names=['isim', 'yas', 'bölüm', 'not'],
                skipinitialspace=True
            )
            
            # Tamamen boş satırları temizle
            self.df.dropna(how='all', inplace=True)
            
            if self.df.empty:
                raise ValueError("CSV dosyası boş.")
                
            # Sayısal dönüşümleri yap ve hatalı/boş satırları ele
            self.df['not'] = pd.to_numeric(self.df['not'], errors='coerce')
            self.df['yas'] = pd.to_numeric(self.df['yas'], errors='coerce')
            self.df.dropna(subset=['not'], inplace=True)
            
            print("Veri başarıyla okundu:")
            print(self.df)
            
        except FileNotFoundError:
            self.df = None
            print(f"Hata: Dosya bulunamadı -> {self.dosya_yolu}")
        except pd.errors.EmptyDataError:
            self.df = None
            print("Hata: CSV dosyası boş.")
        except ValueError as error:
            self.df = None
            print(f"Hata: {error}") 
        except Exception as e:
            self.df = None
            print(f"Beklenmeyen bir hata oluştu: {e}")
            
    def numpy_ile_hesapla(self):
        if self.df is None or self.df.empty:
            print("Hesaplama için uygun veri yok.")
            return
        try:
            notlar = self.df['not'].to_numpy()
            print("\n--- NumPy İstatistikleri ---")
            print(f"Ortalama: {np.mean(notlar):.2f}")
            print(f"Medyan: {np.median(notlar)}")
            print(f"Standart Sapma: {np.std(notlar):.2f}")
            print(f"Minimum: {np.min(notlar)}")
            print(f"Maksimum: {np.max(notlar)}")
        except Exception as e:
            print(f"NumPy hesaplama hatası: {e}")    
             
    def pandas_ile_filtrele(self, min_not):
        if self.df is None or self.df.empty:
            print("Filtreleme için uygun veri yok.")
            return
        try:
            filtrelenmis_df = self.df[self.df['not'] >= min_not]
            print(f"\n--- {min_not} ve Üzeri Not Alan Öğrenciler ---")
            print(filtrelenmis_df)
            
            bilgisayar_ogrencileri = filtrelenmis_df[filtrelenmis_df['bölüm'] == 'Bilgisayar Mühendisliği']
            print("\n--- Bilgisayar Mühendisliği (Başarılı Öğrenciler) ---")
            print(bilgisayar_ogrencileri)
            
            yasi_buyuk_olanlar = filtrelenmis_df[filtrelenmis_df['yas'] > 21]
            print("\n--- Yaşı 21'den Büyük Olan (Başarılı Öğrenciler) ---")
            print(yasi_buyuk_olanlar)
        except Exception as e:
            print(f"Pandas filtreleme hatası: {e}")  
            
    def matplotlib_ile_grafik(self):
        if self.df is None or self.df.empty:
            print("Grafik çizilecek veri bulunamadı.")
            return
        try:
            plt.figure(figsize=(10, 5))
            bars = plt.bar(self.df['isim'], self.df['not'], color='steelblue', edgecolor='black')
            
            # Çubukların üzerine tam not değerlerini yazdır
            for bar in bars:
                yval = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2, yval + 1.5, f"{int(yval)}", ha='center', va='bottom', fontweight='bold')
            
            plt.title('Öğrenci Not Grafiği')
            plt.xlabel('Öğrenci İsimleri')
            plt.ylabel('Notlar')
            plt.ylim(0, 105)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.tight_layout()
            plt.show()
        except Exception as e:
            print(f"Matplotlib grafik hatası: {e}")  

    def tum_analizi_calistir(self, min_not):
        self.veriyi_oku()
        if self.df is None or self.df.empty:
            print("Analiz durduruldu.")
            return  
        self.numpy_ile_hesapla()
        self.pandas_ile_filtrele(min_not)
        self.matplotlib_ile_grafik()      

if __name__ == "__main__":
    dosya_yolu = "öğrenci_notlari.csv"
    min_not = 80
    analiz = ÖğrenciNotAnaliz(dosya_yolu)
    analiz.tum_analizi_calistir(min_not)