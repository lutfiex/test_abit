import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import multiprocessing
import time
import read_indodax
import read_binance 

def binance_read():
    while(1):
        data_binance = read_binance.read("https://api.binance.com/api/v3/ticker?symbol=","BTCUSDT")
        # print(a)
        # time.sleep(0.001)

def indodax_read():
    while(1):
        data_indodax = read_indodax.read("https://indodax.com/api/btc_usdt/ticker")

def main():
    task_binance = multiprocessing.Process(target=binance_read)
    task_indodax = multiprocessing.Process(target=indodax_read)
    
    task_binance.daemon = True
    task_indodax.daemon = True

    task_indodax.start()
    task_binance.start()
    try:
        while True:
            time.sleep(0.001)
    except KeyboardInterrupt:
        print("\nMain: Diterima KeyboardInterrupt. Menghentikan program.")

if __name__ == "__main__":
    main()
