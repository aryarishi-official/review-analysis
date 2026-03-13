import sqlite3
def get_db_connection():
    conn = sqlite3.connect('reviews.db')
    conn.row_factory = sqlite3.Row
    return conn
def save_review(review,sentiment,score):
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS reviews
                 (review TEXT, sentiment TEXT,score INTEGER)''')
    c.execute("INSERT INTO reviews (review, sentiment, score) VALUES (?, ?, ?)", (review, sentiment, score))
    conn.commit()
    conn.close()
