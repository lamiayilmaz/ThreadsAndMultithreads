
def amdahlYasasi(S,N):
   
    return 1/( S +((1-S)/N))


N = float(input(f"Lutfen islemci cekirdegi sayisini giriniz:"))
while N <= 0:
  N = float(input(f"İslemci cekirdegi sayisi 0'dan kucuk veya esit olamaz. Lutfen islemci cekirdegi sayisini giriniz:"))  

S = float(input("Lutfen seri olarak gerceklestirilmesi gereken parcanin tum uygulamaya oranini giriniz:"))
while S <= 0:
  S = float(input(f"Bu deger 0'dan kucuk veya esit olamaz. Lutfen islemci cekirdegi sayisini giriniz:"))  

hizlanma = amdahlYasasi(S,N)
print("hizlanma:",hizlanma)
