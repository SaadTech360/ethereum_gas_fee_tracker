import requests

API_KEY = "6N86JDAADABTVHYZT958EYRDVCPRRPBUV5"
Etherscan_url = f"https://api.etherscan.io/api?module=gastracker&action=gasoracle&apikey={API_KEY}"

# response = requests.get(Etherscan_url)
# data = response.json()['result']
# base_fee = data['suggestBaseFee']
# proposed_gas_fee = data['ProposeGasPrice']
# standard_gas_fee = data['SafeGasPrice']

# priority_fee = proposed_gas_fee - base_fee

def estimate_gas_fee(gas_used=2100):
    """ create gas fee estimation"""

    try:
        response = requests.get(Etherscan_url)
        data = response.json()['result']
        base_fee = float(data['suggestBaseFee'])
        proposed_gas_fee = float(data['ProposeGasPrice'])
        lower_gas_fee = float(data['SafeGasPrice'])
        fast_gas_fee = float(data['FastGasPrice'])
    
        priority_fee = proposed_gas_fee - base_fee

        total_fee = gas_used * (base_fee + priority_fee) # value is in gwei
        total_fee_eth = total_fee / 1e9
        return {
            'priority fee':f'{priority_fee:.7f}',
            'total fee gwei': total_fee,
            "total_fee_eth" : f'{total_fee_eth:.7f}',

        }
        print(ret)
    except:
        print('error fecthing data')
        
g=estimate_gas_fee()
print(g['total_fee_eth'])


