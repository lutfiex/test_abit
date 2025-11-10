import requests
import json

def read_all_lastprice_usdt():
    
    link = 'https://api.binance.com/api/v3/ticker?symbols=["BTCUSDT","ETHUSDT","BNBUSDT","SHIBUSDT","PEPEUSDT","BTTUSDT","XECUSDT","BONKUSDT","LUNCUSDT","FLOKIUSDT","PUNDIXUSDT"]'
    try:  
        print(link)
#         # 1. Make a GET request
        response = requests.get(link)
        
        response.raise_for_status() 
        
        data = response.json()

#         # 3. Access the data
        btc = data["lastPrice"]
        last = data['lastPrice']
        high = data['highPrice']
        low = data['lowPrice']


#         # print("last",last)
#         # print("high",high)
#         # print("low",low)
        print(data)

        return (open,last,high,low) 
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to API: {e}")



def read(url,coin)->list:
   try:
        link = url + coin
        print(link)
#         # 1. Make a GET request
        response = requests.get(link)
        
        response.raise_for_status() 
        
        data = response.json()

#         # 3. Access the data
        open = data["openPrice"]
        last = data['lastPrice']
        high = data['highPrice']
        low = data['lowPrice']


#         # print("last",last)
#         # print("high",high)
#         # print("low",low)
        # print(data)

        return (open,last,high,low) 
   except requests.exceptions.RequestException as e:
        print(f"Error connecting to API: {e}")


# read("https://api2.binance.com/api/v3/ticker?symbol=","BTCUSDT")