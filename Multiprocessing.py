from multiprocessing import Process
import time
import os

def islemYap(sayi):
    print(f"İslem:{os.getpid()}, sayi:{sayi}, kare:{sayi*sayi}")
    time.sleep(2)

if __name__ == "__main__":
    sayilar = [1, 2, 3, 4]
    islemler = []

    for sayi in sayilar:
        islem = Process(target=islemYap, args =(sayi, ))
        islemler.append(islem)
        islem.start()

    for islem in islemler:
        islem.join()

    print("Tum islemler tamamlandi")

