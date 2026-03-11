import psycopg2


def getConnection():
    try:
        connection = psycopg2.connect(
            host="localhost",
            database="studentdb",
            user="postgres",
            password="your_password"   
        )
        print("Connected to PostgreSQL successfully!")
        return connection
    except Exception as e:
        print("Error connecting to database:", e)
        return None


def create_table(conn):
    try:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50),
            email VARCHAR(100),
            age INT
        )
        """)

        conn.commit()
        print("Table 'students' created successfully!")

        cursor.close()

    except Exception as e:
        print("Error creating table:", e)



def insert_data(conn):
    try:
        cursor = conn.cursor()

        students = [
            ("Alice", "alice@email.com", 21),
            ("Bob", "bob@email.com", 22),
            ("Charlie", "charlie@email.com", 20),
            ("David", "david@email.com", 23)
        ]

        cursor.executemany(
            "INSERT INTO students (name, email, age) VALUES (%s, %s, %s)",
            students
        )

        conn.commit()
        print("Sample student records inserted successfully!")

        cursor.close()

    except Exception as e:
        print("Error inserting data:", e)



def retrieve_data(conn):
    try:
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()

        print("\nStudent Records:")
        for row in rows:
            print(row)

        cursor.close()

    except Exception as e:
        print("Error retrieving data:", e)




connection = getConnection()

if connection:
    create_table(connection)
    insert_data(connection)
    retrieve_data(connection)
    connection.close()
    print("\nDatabase connection closed.")