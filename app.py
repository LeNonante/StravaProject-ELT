from assets.strava_api_functions import getActivities, getAllAthletes
from assets.google_sending_functions import send_data_to_bigquery

mes_donnees = [
    {
        "activity_id": 12345,
        "athlete_name": "Aurelien",
        "ingestion_datetime": "1766340384",
        "raw_data": {"distance": 10000, "type": "Run"} # Si ta colonne est TYPE JSON
    },
    {
        "activity_id": 67890,
        "athlete_name": "Aurelien",
        "ingestion_datetime": "1766340384",
        "raw_data": {"distance": 5000, "type": "Ride"}
    }
]

send_data_to_bigquery(mes_donnees)