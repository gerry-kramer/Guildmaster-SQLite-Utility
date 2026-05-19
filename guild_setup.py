import sqlite3

def main():
    conn = sqlite3.connect("guild.db")
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS adventurers")
    cursor.execute("DROP TABLE IF EXISTS quests")

    cursor.execute("""
    CREATE TABLE adventurers (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        class_type TEXT NOT NULL,
        level INTEGER DEFAULT 1,
        gold INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE quests (
        quest_id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        difficulty INTEGER,
        reward_gold INTEGER
    )
    """)

    with open("guild_data.txt", "r") as data:
        for line in data:
            parts = line.strip().split(",")

            if parts[0] == "adventurer":
                _, name, class_type, level, gold = parts
                cursor.execute("""
                    INSERT INTO adventurers (name, class_type, level, gold)
                    VALUES (?, ?, ?, ?)
                """, (name, class_type, int(level), int(gold)))

            elif parts[0] == "quest":
                _, title, difficulty, reward_gold = parts
                cursor.execute("""
                    INSERT INTO quests (title, difficulty, reward_gold)
                    VALUES (?, ?, ?)
                """, (title, int(difficulty), int(reward_gold)))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    main()