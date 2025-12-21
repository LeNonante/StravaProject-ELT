from google.cloud import bigquery
import os
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "credentials.json"

client = bigquery.Client()
"""
#Lister les tables dans un dataset
dataset_id = 'dashboardstrava-grafana.strava_data'
tables = client.list_tables(dataset_id)


print("Connexion réussie ! Tables trouvées :")
for table in tables:
    print(f"- {table.table_id}")
"""    

#Envoi de données à une table
def send_data_to_bigquery(data, project_id, dataset_id, table_id):
    table_ref = f'{project_id}.{dataset_id}.{table_id}'
    table = table_id
    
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
        
        

def get_last_timestamp(project_id, dataset_id, table_id, column_name="ingestion_datetime"):
    """
    Récupère la date la plus récente d'une colonne.
    Retourne un timestamp UNIX (secondes) prêt pour l'API Strava.
    """
    full_table_id = f"{project_id}.{dataset_id}.{table_id}"
    
    # La requête SQL : On cherche le MAX de la colonne
    sql = f"""
        SELECT MAX({column_name}) as max_date
        FROM `{full_table_id}`
    """

    try:
        job = client.query(sql)
        result = list(job.result()) # On exécute et on transforme en liste
        
        # On récupère la valeur de la première (et seule) ligne
        last_date = result[0].max_date
        
        if last_date:
            # Strava a besoin d'un timestamp UNIX (ex: 1704067200)
            return int(last_date.timestamp())
        else:
            # Si last_date est None (Table vide), on retourne 0
            return 0
            
    except Exception as e:
        print(f"Erreur (ou table inexistante) : {e}")
        return 0