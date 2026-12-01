import requests

api_url = 'https://api.api-ninjas.com/v1/animals?name=bird'
response = requests.get(api_url, headers={'X-Api-Key': 'A4gR1igA43vhlwlFHeO0Fa2Atg7G10sYc5MlN4Bx'})
if response.status_code == requests.codes.ok:
    print(response.text)
else:
    print("Error:", response.status_code, response.text)