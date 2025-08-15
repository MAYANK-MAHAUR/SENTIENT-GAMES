import sqlite3

def setup_database():
    conn = sqlite3.connect('global_leaderboard.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS global_winners (
            user_id TEXT PRIMARY KEY,
            username TEXT,
            game_name TEXT,
            host_id TEXT,
            host_name TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == '__main__':
    setup_database()
    print("Database 'global_leaderboard.db' and table 'global_winners' are ready!")