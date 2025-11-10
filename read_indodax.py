import requests
import json

def read(url)->list:
# url = "https://indodax.com/api/btc_usdt/ticker"
    try:
        # 1. Make a GET request
        response = requests.get(url)
        
        response.raise_for_status() 
        
        data = response.json()
        rate = data['ticker']
        # 3. Access the data
        buy = data['ticker']['buy']
        sell = data['ticker']['sell']
        last = data['ticker']['last']
        high = data['ticker']['high']
        low = data['ticker']['low']

        # print("buy",buy)
        # print("sell",sell)
        # print("last",last)
        # print("high",high)
        # print("low",low)
        # print(rate)

        return (buy,sell,last,high,low)

    except requests.exceptions.RequestException as e:
        print(f"Error connecting to API: {e}")