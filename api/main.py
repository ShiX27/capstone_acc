
import os
import sqlite3

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(title="ACC Reality Check API")

# Find acc.db in the same folder as this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "acc.db")


def get_db():
    if not os.path.exists(DB_PATH):
        raise RuntimeError(f"Database not found at {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def get_latest_ratings(conn):
    """Get each team's most recent Torvik rating."""
    return """
        SELECT r.*
        FROM ratings r
        JOIN (
            SELECT team_id, MAX(snapshot_date) AS latest_date
            FROM ratings
            GROUP BY team_id
        ) latest
        ON r.team_id = latest.team_id
        AND r.snapshot_date = latest.latest_date
    """


def find_team(conn, name):
    """Find a team by ESPN name, Torvik name, or team ID."""
    team = conn.execute("""
        SELECT *
        FROM teams
        WHERE LOWER(team_id) = LOWER(?)
           OR LOWER(espn_name) = LOWER(?)
           OR LOWER(torvik_name) = LOWER(?)
        LIMIT 1
    """, (name, name, name)).fetchone()

    if team is None:
        raise HTTPException(status_code=404, detail="Team not found")

    return team


@app.get("/")
def home():
    return {"message": "ACC Reality Check API is running"}


# 1. All 18 ACC teams
@app.get("/teams")
def get_teams():
    conn = get_db()

    query = f"""
        WITH latest_ratings AS (
            {get_latest_ratings(conn)}
        ),
        team_stats AS (
            SELECT
                tg.team_id,
                COUNT(*) AS games_played,
                SUM(tg.win) AS wins,
                COUNT(*) - SUM(tg.win) AS losses,
                AVG(tg.margin) AS efficiency_margin
            FROM team_games tg
            GROUP BY tg.team_id
        ),
        opponent_stats AS (
            SELECT
                tg.team_id,
                AVG(r.barthag) AS avg_opponent_barthag
            FROM team_games tg
            LEFT JOIN latest_ratings r
                ON tg.opponent_id = r.team_id
            GROUP BY tg.team_id
        )
        SELECT
            t.team_id,
            t.espn_name,
            t.torvik_name,
            COALESCE(s.wins, 0) AS wins,
            COALESCE(s.losses, 0) AS losses,
            s.efficiency_margin,
            o.avg_opponent_barthag
        FROM teams t
        LEFT JOIN team_stats s ON t.team_id = s.team_id
        LEFT JOIN opponent_stats o ON t.team_id = o.team_id
        WHERE t.is_acc = 1
        ORDER BY s.efficiency_margin DESC
    """

    rows = conn.execute(query).fetchall()
    conn.close()

    results = []

    for row in rows:
        team = dict(row)

        wins = team["wins"]
        losses = team["losses"]
        margin = team["efficiency_margin"]
        opponent_barthag = team["avg_opponent_barthag"]

        # A short descriptive label defined by our team
        if wins + losses > 0 and losses == 0:
            label = "Unbeaten"
        elif wins + losses > 0 and wins / (wins + losses) >= 0.70:
            label = "Winning record"
        elif margin is not None and margin >= 10:
            label = "Strong efficiency"
        elif opponent_barthag is not None and opponent_barthag >= 0.60:
            label = "Tough schedule"
        else:
            label = "In the mix"

        team["record"] = f"{wins}-{losses}"
        team["label"] = label
        results.append(team)

    return results


# 2. One team's summary and last five games
@app.get("/teams/{team}")
def get_team(team: str):
    conn = get_db()

    selected_team = find_team(conn, team)
    team_id = selected_team["team_id"]

    summary = conn.execute(f"""
        SELECT
            t.team_id,
            t.espn_name,
            t.torvik_name,
            COUNT(tg.game_id) AS games_played,
            SUM(tg.win) AS wins,
            COUNT(tg.game_id) - SUM(tg.win) AS losses,
            AVG(tg.margin) AS avg_margin
        FROM teams t
        LEFT JOIN team_games tg ON t.team_id = tg.team_id
        WHERE t.team_id = ?
        GROUP BY t.team_id
    """, (team_id,)).fetchone()

    last_five = conn.execute("""
        SELECT
            tg.game_date,
            opponent.espn_name AS opponent,
            tg.points_for,
            tg.points_against,
            tg.margin,
            tg.win,
            CASE
                WHEN tg.win = 1 THEN 'W'
                ELSE 'L'
            END AS result
        FROM team_games tg
        LEFT JOIN teams opponent
            ON tg.opponent_id = opponent.team_id
        WHERE tg.team_id = ?
        ORDER BY tg.game_date DESC
        LIMIT 5
    """, (team_id,)).fetchall()

    conn.close()

    result = dict(summary)
    result["record"] = f"{result['wins'] or 0}-{result['losses'] or 0}"
    result["last_five_games"] = [dict(game) for game in last_five]

    return result


# 3. All games on a given date
@app.get("/games")
def get_games(date: str = Query(..., description="Date in YYYY-MM-DD format")):
    conn = get_db()

    rows = conn.execute("""
        SELECT
            g.game_id,
            g.game_date,
            home.espn_name AS home_team,
            away.espn_name AS away_team,
            g.home_score,
            g.away_score,
            g.neutral_site
        FROM games g
        LEFT JOIN teams home ON g.home_team_id = home.team_id
        LEFT JOIN teams away ON g.away_team_id = away.team_id
        WHERE g.game_date = ?
        ORDER BY g.start_time_utc
    """, (date,)).fetchall()

    conn.close()

    return [dict(row) for row in rows]


# 4. Compare two teams
@app.get("/matchup")
def get_matchup(a: str, b: str):
    conn = get_db()

    team_a = find_team(conn, a)
    team_b = find_team(conn, b)

    ratings_query = get_latest_ratings(conn)

    ratings = conn.execute(f"""
        SELECT *
        FROM ({ratings_query})
        WHERE team_id IN (?, ?)
    """, (team_a["team_id"], team_b["team_id"])).fetchall()

    rating_lookup = {row["team_id"]: dict(row) for row in ratings}

    if team_a["team_id"] not in rating_lookup:
        raise HTTPException(status_code=404, detail=f"No rating found for {a}")

    if team_b["team_id"] not in rating_lookup:
        raise HTTPException(status_code=404, detail=f"No rating found for {b}")

    def get_efficiency_margin(team_id):
        row = conn.execute("""
            SELECT AVG(margin) AS avg_margin
            FROM team_games
            WHERE team_id = ?
        """, (team_id,)).fetchone()
        return row["avg_margin"]

    margin_a = get_efficiency_margin(team_a["team_id"])
    margin_b = get_efficiency_margin(team_b["team_id"])

    gap = margin_a - margin_b if margin_a is not None and margin_b is not None else None

    if gap is None:
        favorite = None
    elif gap > 0:
        favorite = team_a["espn_name"]
    elif gap < 0:
        favorite = team_b["espn_name"]
    else:
        favorite = "Even"

    conn.close()

    return {
        "team_a": {
            "name": team_a["espn_name"],
            "rating": rating_lookup[team_a["team_id"]],
            "efficiency_margin": margin_a
        },
        "team_b": {
            "name": team_b["espn_name"],
            "rating": rating_lookup[team_b["team_id"]],
            "efficiency_margin": margin_b
        },
        "favorite": favorite,
        "efficiency_margin_gap": gap
    }


# 5. ACC player statistical leaders
@app.get("/leaders")
def get_leaders(stat: str = "points"):
    allowed_stats = {
        "points", "rebounds", "assists", "steals", "blocks"
    }

    if stat not in allowed_stats:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid stat. Choose one of: {', '.join(sorted(allowed_stats))}"
        )

    conn = get_db()

    # The stat column is safe to insert because it was checked
    # against the allowed list above.
    query = f"""
        SELECT
            pg.player_id,
            pg.player_name,
            t.espn_name AS team,
            COUNT(DISTINCT pg.game_id) AS games_played,
            SUM(pg.{stat}) AS total_stat,
            AVG(pg.{stat}) AS per_game
        FROM player_games pg
        JOIN teams t ON pg.team_id = t.team_id
        WHERE t.is_acc = 1
        GROUP BY pg.player_id, pg.player_name, t.team_id
        HAVING COUNT(DISTINCT pg.game_id) > 0
        ORDER BY per_game DESC
        LIMIT 25
    """

    rows = conn.execute(query).fetchall()
    conn.close()

    return {
        "stat": stat,
        "leaders": [dict(row) for row in rows]
    }
