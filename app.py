from assets.strava_api_functions import getActivities, getAllAthletes
from assets.google_sending_functions import send_data_to_bigquery, get_last_timestamp
from datetime import datetime

project_id = "dashboardstrava-grafana"
dataset_id = "strava_data"
table_id = "test_table_aurelien"

mes_donnees = [] #Liste qui va contenir toutes les données à envoyer

# Récupérer le dernier timestamp ingéré
ts=get_last_timestamp(project_id, dataset_id, table_id,"ingestion_datetime")

users = getAllAthletes()
for user in users:
    activities = getActivities(user, after_timestamp=ts)
    for activity in activities:
        date_str = activity['start_date']
        dt_object = datetime.fromisoformat(date_str)#On convertit en objet datetime
        ts_activity = str(int(dt_object.timestamp()))#On convertit en timestamp UNIX (secondes)
        
        # On ajoute la donnée d'ingestion
        id=activity['id']
        dico={
            "athlete_name": user,
            "activity_id": id,
            "ingestion_datetime": ts_activity,
            "raw_data": activity
        }
        mes_donnees.append(dico)
        


send_data_to_bigquery(mes_donnees, project_id, dataset_id, table_id)