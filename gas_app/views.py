# gas_app/views.py
import time
from django.shortcuts import render, redirect
from django.contrib import messages
import requests
from decouple import config

API_KEY = config('API_KEY')
def estimate_gas_fee(gas_used=2100):
    """ create gas fee estimation"""
    ETS_API = f"https://api.etherscan.io/api?module=gastracker&action=gasoracle&apikey={API_KEY}"


    try:
        response = requests.get(ETS_API)
        data = response.json()['result']
        latest_block = data['LastBlock']
        base_fee = float(data['suggestBaseFee'])
        gas_ratio = float(data['gasUsedRatio'][2]) 
        proposed_gas_fee = float(data['ProposeGasPrice'])
        lower_gas_fee = float(data['SafeGasPrice'])
        fast_gas_fee = float(data['FastGasPrice'])
    
        priority_fee = proposed_gas_fee - base_fee

        total_fee = gas_used * (base_fee + priority_fee) # value is in gwei
        total_fee_eth = total_fee / 1e9
        return {
             'latest_block': latest_block,
             'base': base_fee,
             'gas_ratio': f'{gas_ratio:.2f}',
            'priority_fee':f'{priority_fee:.7f}',
            'total_fee_gwei': f'{total_fee:.7f}',
            'total_fee_eth' : f'{total_fee_eth:.7f}',

        }
    
    except:
        # print('error fecthing data')
        raise ValueError(' Failed to fetch data')

def index(request):
    """ display the homepage"""
    try:
        estimate = estimate_gas_fee()
        priority_fee = estimate['priority_fee']
        total_fee = estimate['total_fee_gwei']
        total_fee_eth = estimate['total_fee_eth']
        latest_block = estimate['latest_block']
        base = estimate['base']
        gas_ratio = estimate['gas_ratio']
        
        

        context = {
         'priority_fee': priority_fee,
         'total_fee' : total_fee,
         'total_fee_eth' : total_fee_eth,
         'base': base,
         'latest_block': latest_block,
         'gas_ratio' : gas_ratio,
         
         }

        return render(request, 'gas_app/index.html',context)



    except ValueError as e:
            messages.error(request, str(e))
    
    return render(request, 'gas_app/index.html')

estimate_gas_fee()

