import sqlite3

DB_NAME = "learner.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def create_table():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS learners(

        learner_id TEXT PRIMARY KEY,
        name TEXT,
        programme TEXT,
        quiz_mark INTEGER,
        learner_type TEXT,
        registration_date TEXT

    )
    """)

    conn.commit()
    conn.close()

# INSERT

def insert_learner(learner):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR REPLACE INTO learners(
        learner_id,
        name,
        programme,
        quiz_mark,
        learner_type,
        registration_date
    ) VALUES (?, ?, ?, ?, ?, ?)
    """, (
        learner.learner_id,
        learner.name,
        learner.programme,
        learner.quiz_mark,
        learner.learner_type,
        learner.reg_date
    ))

    conn.commit()
    conn.close()

# SELECT

def select_learner(learner_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM learners WHERE learner_id = ?
    """, (learner_id,))

    result = cursor.fetchone()
    conn.close()
    return result

    # UPDATE
    def update_mark(learner_id, mark):

    conn = connect_db()

    try:

        conn.execute(
            """
            UPDATE learners
            SET quiz_mark=?
            WHERE learner_id=?
            """,
            (mark, learner_id)
        )

        conn.commit()

    except:
        conn.rollback()

    finally:
        conn.close()

# DELETE 
def delete_learner(learner_id):

    conn = connect_db()

    conn.execute(
        """
        DELETE FROM learners
        WHERE learner_id=?
        """,
        (learner_id,)
    )

    conn.commit()
    conn.close()

    # zip backup
    import zipfile

with zipfile.ZipFile(
    "backup.zip",
    "w"
) as z:

    z.write("report.txt")