import sqlite3
import pandas as pd
import sys

# ==========================================
# DATABASE SETUP
# ==========================================
def connect_db():
    """Connects to DB and sets up the teams table."""
    conn = sqlite3.connect('event_tracker.db')
    cursor = conn.cursor()
    # Notice AUTOINCREMENT: The database assigns the Team ID automatically
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS teams (
            team_id INTEGER PRIMARY KEY AUTOINCREMENT,
            team_name TEXT UNIQUE NOT NULL,
            clues_solved INTEGER DEFAULT 0,
            total_score INTEGER DEFAULT 0,
            status TEXT DEFAULT 'Active'
        )
    ''')
    conn.commit()
    return conn

def get_dataframe(conn):
    """Fetches the current database as a Pandas DataFrame."""
    return pd.read_sql_query("SELECT * FROM teams", conn, index_col="team_id")

# ==========================================
# EVENT OPERATIONS
# ==========================================
def register_team(conn):
    try:
        name = input('\nEnter Team Name: ').strip()
        if not name:
            print("❌ Team name cannot be empty.")
            return

        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO teams (team_name, clues_solved, total_score, status)
            VALUES (?, 0, 0, 'Active')
        ''', (name,))
        conn.commit()
        print(f"\n✅ Team '{name}' registered successfully! Team ID: {cursor.lastrowid}")
    except sqlite3.IntegrityError:
        print(f"\n❌ A team with the name '{name}' already exists.")

def update_progress(conn):
    try:
        team_id = int(input('\nEnter Team ID: '))
        points = int(input('Enter points to add (e.g., 50): '))
        clues = int(input('How many clues/stages just solved? (usually 1): '))
        
        cursor = conn.cursor()
        # Fetch current stats first to ensure team exists
        cursor.execute("SELECT team_name, clues_solved, total_score FROM teams WHERE team_id = ?", (team_id,))
        result = cursor.fetchone()
        
        if result:
            new_clues = result[1] + clues
            new_score = result[2] + points
            cursor.execute('''
                UPDATE teams 
                SET clues_solved = ?, total_score = ? 
                WHERE team_id = ?
            ''', (new_clues, new_score, team_id))
            conn.commit()
            print(f"\n✅ {result[0]} updated! Total Score: {new_score} | Clues Solved: {new_clues}")
        else:
            print("\n❌ Team ID not found.")
    except ValueError:
        print("\n❌ Invalid input. Please enter numerical values for IDs and points.")

def eliminate_team(conn):
    try:
        team_id = int(input('\nEnter Team ID to eliminate/disqualify: '))
        cursor = conn.cursor()
        cursor.execute("UPDATE teams SET status = 'Eliminated' WHERE team_id = ?", (team_id,))
        if cursor.rowcount > 0:
            conn.commit()
            print(f"\n✅ Team {team_id} has been marked as Eliminated.")
        else:
            print("\n❌ Team ID not found.")
    except ValueError:
        print("\n❌ Invalid input. Team ID must be a number.")

# ==========================================
# LEADERBOARD & ANALYTICS (Pandas)
# ==========================================
def show_leaderboard(conn):
    df = get_dataframe(conn)
    if df.empty:
        print("\nNo teams registered yet.")
        return

    # Filter out eliminated teams and sort by score descending
    active_teams = df[df['status'] == 'Active'].copy()
    leaderboard = active_teams.sort_values(by=['total_score', 'clues_solved'], ascending=[False, False])
    
    print('\n' + '='*50)
    print("🏆 LIVE EVENT LEADERBOARD 🏆".center(50))
    print('='*50)
    if leaderboard.empty:
        print("No active teams remaining.")
    else:
        # Drop the status column just for the clean display
        print(leaderboard[['team_name', 'total_score', 'clues_solved']].to_string())

def event_analytics(conn):
    df = get_dataframe(conn)
    if df.empty:
        print("\nNo data available.")
        return

    print("\n--- Event Statistics ---")
    total_teams = len(df)
    active_teams = len(df[df['status'] == 'Active'])
    
    if df['total_score'].sum() > 0:
        top_team = df.loc[df['total_score'].idxmax()]
        print(f"🥇 Current Leader: {top_team['team_name']} ({top_team['total_score']} pts)")
    
    print(f"👥 Total Teams Registered: {total_teams}")
    print(f"🏃 Active Teams Remaining: {active_teams}")
    print(f"🧩 Total Clues Solved Across Event: {df['clues_solved'].sum()}")
    print(f"📊 Average Score per Team: {df['total_score'].mean():.1f}")

# ==========================================
# MAIN MENU
# ==========================================
def main():
    conn = connect_db()
    
    while True:
        print("\n" + "="*50)
        print("🎯 EVENTMASTER LOGISTICS 🎯".center(50))
        print("="*50)
        print("1. Register New Team")
        print("2. Log Points & Clues")
        print("3. Show Live Leaderboard")
        print("4. Event Analytics")
        print("5. Eliminate Team")
        print("6. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            register_team(conn)
        elif choice == '2':
            update_progress(conn)
        elif choice == '3':
            show_leaderboard(conn)
        elif choice == '4':
            event_analytics(conn)
        elif choice == '5':
            eliminate_team(conn)
        elif choice == '6':
            print("\nShutting down event tracker. Goodbye!")
            conn.close()
            sys.exit()
        else:
            print("\n❌ Invalid choice.")

if __name__ == "__main__":
    main()