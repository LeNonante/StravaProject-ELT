import os
import requests
from dotenv import load_dotenv

load_dotenv()

# Récupération des variables d'environnement
dico_variables = {
    "Aurelien": {
        "client_id": os.getenv("AURELIEN_CLIENT_ID"),
        "refresh_token": os.getenv("AURELIEN_REFRESH_TOKEN"),
        "client_secret": os.getenv("AURELIEN_CLIENT_SECRET")
    },
    "Louis": {
        "client_id": os.getenv("LOUIS_CLIENT_ID"),
        "refresh_token": os.getenv("LOUIS_REFRESH_TOKEN"),
        "client_secret": os.getenv("LOUIS_CLIENT_SECRET")
    }
}

def refresh_access_token(athlete_name):
    if athlete_name not in dico_variables:
        raise ValueError("Athlete not found in configuration.")
    
    client_id = dico_variables[athlete_name]["client_id"]
    refresh_token = dico_variables[athlete_name]["refresh_token"]
    client_secret = dico_variables[athlete_name]["client_secret"]
    
    url = "https://www.strava.com/oauth/token"
    
    payload = {
        'client_id': client_id,
        'client_secret': client_secret,
        'grant_type': 'refresh_token',
        'refresh_token': refresh_token
    }
    
    print(f"Demande de rafraîchissement du token pour {athlete_name}...")
    response = requests.post(url, data=payload)
    
    if response.status_code == 200:
        data = response.json()
        return data['access_token']
    else:
        return None, None

def getActivities(athlete_name, after_timestamp=None):
    url = "https://www.strava.com/api/v3/athlete/activities"
    access_token=refresh_access_token(athlete_name)
    headers = {"Authorization": f"Bearer {access_token}"}
    
    all_activities = []
    page = 1
    
    while True:
        # On demande 200 activités par page pour aller vite
        params = {'per_page': 200, 'page': page, 'after': after_timestamp}
        response = requests.get(url, headers=headers, params=params)
        
        data = response.json()
        
        # Si la liste est vide, on a fini
        if not data:
            break
            
        all_activities.extend(data)
        page += 1
    return all_activities

def getAllAthletes():
    return list(dico_variables.keys())