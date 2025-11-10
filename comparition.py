import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import multiprocessing
import time
import read_indodax
import read_binance 



def binance_read(last_data_binance,binance_coin):
    while(1):
        for i in range(len(binance_coin)):
            data_binance = read_binance.read("https://api.binance.com/api/v3/ticker?symbol=",binance_coin[i])
            # print(data_binance)
            # time.sleep(0.001).
            try:
                last_data_binance[i] = float(data_binance[1])
            except (ValueError, TypeError, IndexError):
                print("Binance Read Error: Skipping update for this cycle.")
        

def indodax_read(last_data_indodax,indodax_coin):
    while(1):
        for i in range(len(indodax_coin)):
            data_indodax = read_indodax.read(f"https://indodax.com/api/{indodax_coin[i]}/ticker")
            # print(data_indodax)
            try:
                last_data_indodax[i]= float(data_indodax[2])
            except (ValueError, TypeError, IndexError):
                print("Binance Read Error: Skipping update for this cycle.")
        

def comparition(last_data_binance,last_data_indodax,binance_coin,indodax_coin):
    while(1):

        # print(last_data_binance[0])
        # print(last_data_indodax[0])
        for i in range(len(last_data_indodax)):

            beli = last_data_binance[i]
            jual = last_data_indodax[i]
            if beli == 0 and jual == 0 :
                print("Not ready")
                time.sleep(1)
            else:
                try:
                    b_compare_i = (( beli - jual)/beli)*100
                except:
                    pass
                # i_compare_b = ((last_data[0] - last_data[1] )/last_data[1])*100

                print(f"keuntungan {binance_coin[i]} :: {b_compare_i}")


def main():
    manager = multiprocessing.Manager()
    last_data_binance = manager.list([0,0,0,0,0,0,0,0,0])
    last_data_indodax = manager.list([0,0,0,0,0,0,0,0,0])
    binance_coin = manager.list(["BTCUSDT","ETHUSDT","SHIBUSDT","PEPEUSDT","BTTUSDT","BONKUSDT","LUNCUSDT","FLOKIUSDT","PUNDIXUSDT"]) # "BNBUSDT" "XECUSDT"
    indodax_coin = manager.list(["btc_usdt","eth_usdt","shib_usdt","pepe_usdt","btt_usdt","bonk_usdt","lunc_usdt","floki_usdt","pundix_usdt"])


    task_binance = multiprocessing.Process(target=binance_read,args=(last_data_binance,binance_coin,))
    task_indodax = multiprocessing.Process(target=indodax_read,args=(last_data_indodax,indodax_coin,))
    compare = multiprocessing.Process(target=comparition,args=(last_data_binance,last_data_indodax,binance_coin,indodax_coin,))
    
    task_binance.daemon = True
    task_indodax.daemon = True
    compare.daemon = True

    task_indodax.start()
    task_binance.start()
    compare.start()

    try:
        while True:
            time.sleep(0.001)
    except KeyboardInterrupt:
        print("\nMain: Diterima KeyboardInterrupt. Menghentikan program.")

if __name__ == "__main__":
    main()
