import time

def program_1():
    for i in range(4):
        print(f"Program_1 çalismakta:{i}")
        time.sleep(1)

def program_2():
    for i in range(4):
        print(f"Program_2 çalismakta:{i}")
        time.sleep(1)

if __name__ == "__main__":
    import threading

thread_1 = threading.Thread(target = program_1)
thread_2 = threading.Thread(target = program_2)

thread_1.start()
thread_2.start()

thread_1.join()
thread_2.join()

print("Tüm programlar tamamlanmistir.")
