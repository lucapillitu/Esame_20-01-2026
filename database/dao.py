from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:

    @staticmethod
    def get_artists(n_alb):

        conn = DBConnect.get_connection()
        result = {}
        cursor = conn.cursor(dictionary=True)
        query = """
                select a.id, a.name 
                    FROM artist a 
                    JOIN album a2 
                    on a2.artist_id = a.id 
                    GROUP by a.id, a.name 
                    having COUNT(*)>%s
                """
        try :
            cursor.execute(query, (n_alb,))
            for row in cursor:
                 result[int(row['id'])] = Artist(id=int(row['id']), name=row['name'])
        except Exception as e:
            print(f"Errore nell'esecuzione della query 'get_artists' : {e}")
            result = {}

        finally :
            cursor.close()
            conn.close()
        return result

    @staticmethod
    def get_genre():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT l1.artist_id AS id1, l2.artist_id AS id2, COUNT(DISTINCT t1.genre_id) AS peso
                    FROM album l1, track t1, album l2, track t2
                    WHERE t1.album_id = l1.id
                      AND t2.album_id = l2.id
                      AND t1.genre_id = t2.genre_id
                      AND l1.artist_id < l2.artist_id
                    GROUP BY l1.artist_id, l2.artist_id
                    """
        try:
            cursor.execute(query)
            for row in cursor:
                a1 =row['id1']
                a2 =row['id2']
                result.append([a1,a2,row['peso']])
        except Exception as e:
            print(f"Errore nell'esecuzione della query 'get_artists' : {e}")
            result = []

        finally:
            cursor.close()
            conn.close()
        return result

    @staticmethod
    def get_artisti_validi(soglia_ms):

        conn = DBConnect.get_connection()
        result = set()
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT DISTINCT al.artist_id AS id
                FROM album al
                JOIN track t ON t.album_id = al.id
                WHERE t.milliseconds >= %s
                """
        cursor.execute(query, (soglia_ms,))

        for row in cursor:
            result.add(row['id'])

        cursor.close()
        conn.close()

        return result

