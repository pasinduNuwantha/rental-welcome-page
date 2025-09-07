import requests
import json

response = requests.get('https://fashion-rental-luxe.preview.emergentagent.com/api/dresses/')
dresses = response.json()
print('Sample dress structure:')
print(json.dumps(dresses[0], indent=2))
print(f'Total dresses: {len(dresses)}')
print('All dress names:')
for dress in dresses:
    print(f'- {dress["name"]} (${dress["price_per_day"]}/day)')