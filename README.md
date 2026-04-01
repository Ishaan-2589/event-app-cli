# EventMaster Logistics

A command-line event tracker application for managing teams in competitions or events. Built with Python, SQLite, and Pandas.

## Features

- **Team Registration**: Register new teams with unique names
- **Progress Tracking**: Log points and clues solved for teams
- **Live Leaderboard**: View real-time rankings sorted by score and clues
- **Event Analytics**: Get statistics on teams, scores, and event progress
- **Team Management**: Eliminate or disqualify teams as needed
- **Data Persistence**: All data stored in SQLite database

## Requirements

- Python 3.6+
- pandas
- sqlite3 (built-in with Python)

## Installation

1. Clone or download the repository
2. Ensure Python 3.6+ is installed
3. Install required packages:
   ```bash
   pip install pandas
   ```

## Usage

Run the application:

```bash
python event_app.py
```

### Main Menu Options

1. **Register New Team**: Add a new team to the event
2. **Log Points & Clues**: Update a team's progress with points and solved clues
3. **Show Live Leaderboard**: Display current rankings of active teams
4. **Event Analytics**: View overall event statistics
5. **Eliminate Team**: Mark a team as eliminated/disqualified
6. **Exit**: Close the application

## Database

The application uses SQLite database (`event_tracker.db`) with a `teams` table containing:

- `team_id`: Auto-incrementing unique identifier
- `team_name`: Unique team name
- `clues_solved`: Number of clues/stages completed
- `total_score`: Cumulative points earned
- `status`: 'Active' or 'Eliminated'

## Notes

- Team names must be unique
- Eliminated teams are excluded from leaderboard but remain in database
- All data is persisted between application runs
