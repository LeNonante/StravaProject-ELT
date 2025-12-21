from google.cloud import bigquery
import os
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials.json"

#Lister les tables dans un dataset
client = bigquery.Client()
dataset_id = 'dashboardstrava-grafana.strava_data'
tables = client.list_tables(dataset_id)

print("Connexion réussie ! Tables trouvées :")
for table in tables:
    print(f"- {table.table_id}")
    
#Envoi de données à une table
def send_data_to_bigquery(data):
    table_ref = 'dashboardstrava-grafana.strava_data.test_table_aurelien'
    table = 'test_table_aurelien'
    
    # 2. Configuration du Job de chargement
    job_config = bigquery.LoadJobConfig(
        # WRITE_APPEND = On ajoute à la suite. 
        # WRITE_TRUNCATE = On efface tout et on remplace (utile si tu recharges tout l'historique)
        write_disposition="WRITE_APPEND",
    )
    
    
    try:
        # 3. Lancement du Job (C'est LA différence avec avant)
        job = client.load_table_from_json(
            data, 
            table_ref, 
            job_config=job_config
        )
        
        # 4. On attend que Google finisse le travail (c'est asynchrone)
        job.result() 

        print(f"Succès ! {len(data)} lignes chargées dans {table}.")
            
    except Exception as e:
        print(f"Erreur critique : {e}")
        # Souvent utile pour voir les erreurs de détail :
        if hasattr(e, 'errors'):
             print("Détails:", e.errors)
        
        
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