import multiprocessing
import os
import time

def proceso(nombre):
    print(f"Proceso {nombre} - PID: {os.getpid()}")
    time.sleep(200)

if __name__ == "__main__":
    p1 = multiprocessing.Process(target=proceso, args=("A",))
    p2 = multiprocessing.Process(target=proceso, args=("B",))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Procesos terminados")