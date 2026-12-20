import psycopg


def ping(database_url: str) -> bool:
    """Renvoie True si la base répond à un SELECT 1."""
    try:
        with psycopg.connect(database_url, connect_timeout=2) as conn:
            conn.execute("SELECT 1")
        return True
    except psycopg.OperationalError:
        return False
