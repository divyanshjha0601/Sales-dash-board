def test_connection():
    conn = None
    try:
        conn = test_connection()

        if conn is not None and conn.is_connected():
            print("PASS: Database connection successful")
        else:
            print("FAIL: Connection failed")

    except mysql.connector.Error as e: # type: ignore
        print("Database Error:", e)

    finally:
        if conn is not None and conn.is_connected():
            conn.close()
            print("Connection closed safely.")