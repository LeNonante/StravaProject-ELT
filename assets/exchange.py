import requests

client_id = "???"
client_secret = "???"
code_recupere = "???"

url = "https://www.strava.com/oauth/token"

payload = {
    'client_id': client_id,
    'client_secret': client_secret,
    'code': code_recupere,
    'grant_type': 'authorization_code'
}

print("Demande de token en cours...")
response = requests.post(url, data=payload)

if response.status_code == 200:
    data = response.json()
    print("\n--- SUCCÈS ! GARDE ÇA PRÉCIEUSEMENT ---")
    print(f"Access Token: {data['access_token']}")
    print(f"Refresh Token: {data['refresh_token']}")
    print(f"Expires at: {data['expires_at']}")
else:
    print("Erreur:", response.json())