import sqlite3

def recruit_member(name, class_type, level, gold)->None: # write
    conn = sqlite3.connect("guild.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO adventurers (name, class_type, level, gold)
        VALUES (?, ?, ?, ?)
    """, (name, class_type, level, gold))

    conn.commit()
    conn.close()

def update_member_level(member_id, new_level)->None: # write
    conn = sqlite3.connect("guild.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE adventurers
        SET level = ?
        WHERE id = ?
    """, (new_level, member_id))

    conn.commit()
    conn.close()

def banish_member(member_id)->None: # write
    conn = sqlite3.connect("guild.db")
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM adventurers
        WHERE id = ?
    """, (member_id,))

    conn.commit()
    conn.close()

def get_wealthy_adventurers(min_gold)->list[tuple[str, int]]: # read
    conn = sqlite3.connect("guild.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, gold
        FROM adventurers
        WHERE gold > ?
        ORDER BY gold DESC
    """, (min_gold,))

    rows = cursor.fetchall()
    conn.close()
    return rows

def get_eligible_quests()->list[tuple[str, str]]: # read
    conn = sqlite3.connect("guild.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT adventurers.name, quests.title
        FROM adventurers
        JOIN quests
        ON adventurers.level >= quests.difficulty
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows

def get_class_summary()->list[tuple[str, int, int]]: # read
    conn = sqlite3.connect("guild.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT class_type, COUNT(*), AVG(level)
        FROM adventurers
        GROUP BY class_type
        ORDER BY COUNT(*) DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows