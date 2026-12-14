# Guildmaster's SQLite Utility (Python)
### Created by Gerard (Gerry) Kramer for COP4521 (Programming Secure, Parallel, & Distributed Apps) at FSU
### Submitted April 2026
### Grade received: 100

## Overview

A lightweight relational database utility built in Python using SQLite3. This project simulates a fantasy guild-management system by importing structured data from an external text file into a SQLite database and providing reusable functions for database interaction and querying.

The project demonstrates foundational database concepts including schema creation, CRUD operations, SQL joins, aggregation queries, and Python-based database interaction.

## Tech Stack

- Python 3 (application language)
- SQL (query language)
- sqlite3 (database driver)
- SQLite (storage engine)

## Technologies Used

- Python 3
- SQLite3
- SQL
- Relational Database Design
- CRUD Operations
- File Parsing and Data Import

## Key Features

- Creates and initializes a SQLite database from external text data
- Imports and parses structured guild member and quest data
- Supports adding, updating, and deleting guild members
- Implements SQL JOIN queries to determine quest eligibility
- Generates aggregate statistics using GROUP BY and AVG queries
- Demonstrates reusable database-interaction functions using Python

## How to Run
```bash
python3 guild_setup.py        # populates guild.db with data pulled from guild_data.txt,
# creates guild.db
python3 guild_test.py         # perform operations on the database using actions pulled
# from guild_actions.py

# Note: since guild_test.py is just a script with specific operations pulled from 
# guild_actions.py, feel free to modify guild_test.py to test whatever 
# functionality you wish.
```

## Screenshots

Terminal output after running commands

![Terminal output after running commands](images/terminal_output.png)

Preview for adventurers entries after running `python3 guid_test.py`

![Adventurers preview](images/adventurers_preview.png)

Preview for quests entries after running `python3 guid_test.py`

![Quests preview](images/quests_preview.png)

## File Overview

- `guild_setup.py`: Creates and initializes `guild.db`, imports and parses data from `guild_data.txt`
- `guild_actions.py`: Contains reusable database interaction functions, implements CRUD operations and SQL query logic
- `guild_test.py`: Demonstrates and tests database functionality using functions from `guild_actions.py`
- `guild_data.txt`: Source data used to populate the database

## Note on Repository

This repository was pulled from a separate directory within my personal, private repository for this class. As such, this publicized version contains no version control or commit logs relevant to the actual development of the project. All code present in this repository is either my own original work or allowed starter code as provided by the professor.

## License

This project was created as part of an academic course at Florida State University. Educational and personal use is permitted with attribution.
