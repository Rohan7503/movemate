import pymysql
from config import DB_CONFIG


# ---------------------------------------
# Get a new DB connection
# ---------------------------------------
def get_connection():
    return pymysql.connect(**DB_CONFIG)


# ---------------------------------------
# Call a stored procedure and return results
# ---------------------------------------
def call_procedure(proc_name, args=()):
    """
    Calls a stored procedure with the given name and arguments.

    args must be a tuple.
    """
    connection = get_connection()

    try:
        with connection.cursor() as cursor:
            cursor.callproc(proc_name, args)

            # Try fetching result sets (if the procedure SELECTs)
            result = cursor.fetchall()

        connection.commit()

        return result

    finally:
        connection.close()
