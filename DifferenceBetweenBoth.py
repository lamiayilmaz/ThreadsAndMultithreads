from multiprocessing import Process
import threading
import time

def kareHesapla(sayi):
    print(f" Hesaplaniyor Thread/Process ID : {threading.get_ident()}:{sayi} -> {sayi*sayi}")
    time.sleep(2)

def cokluProgramlama():
    sayilar = [1,2,3,4,5]
    print("Coklu programlama basladi...")
    threads = []

    for sayi in sayilar:
        t = threading.Thread(target = kareHesapla, args = (sayi, ))
        threads.append(t)
        t.start() 

    for t in threads:
        t.join()

    print("Coklu programlama tamamlandi")

def cokluIslemci():
    sayilar = [1,2,3,4,5]
    print("Coklu islemci basladi")
    processes = []

    for sayi in sayilar:
        p = Process(target = kareHesapla, args =(sayi, ))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
    print("Coklu islemci tamamlandi")
    
if __name__ == "__main__":
    cokluProgramlama()
    cokluIslemci()
    
        