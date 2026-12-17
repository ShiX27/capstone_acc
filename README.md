# DS2002 Capstone: ACC Reality Check

## Project Overview
In this project, we analyze the Atlantic Coast Conference (ACC) men's basketball season through the integration of team ratings and game-level statistics from Bart Torvik and ESPN data sources, examining team performance, strength of schedule, and individual player contributions across all 18 ACC teams. Using Python and SQLite, we requested and cleaned data from both sources into a crosswalk and created 6 tables that were saved in a SQLite database entitled acc.db. We then used SQL queries and data analysis to investigate several questions about team performance. To make our analysis more accessible, we developed and deployed an API using FastAPI and PythonAnywhere which contains information from the 6 tables into 5 routes: `/teams`, which retrieves summaries for all 18 ACC teams, `/teams/{team}`, which provides detailed information and the last five games for a specific team, `/games?date=YYYY-MM-DD`, which retrieves games played on a specified date, `/matchup?a=...&b=...`, which compares two ACC teams, and `/leaders?stat=points`, which identifies leading players based on performance.

## Team Members
Simi Chakravarty, Xiangyu Shi, Eyram Golo

## Data Sources
- The CSV: Torvik's Team Ratings
   - torvik_ratings_URL = 'https://barttorvik.com/2027_team_results.csv'
   - Snapshot dates:
      - November 21, 2026
      - November 22, 2026
      - November 24, 2026
      - November 28, 2026
      - December 2, 2026
      - December 5, 2026
      - December 8, 2026
      - December 11, 2026
      - December 13, 2026
      - December 14, 2026
      - December 15, 2026

- The API: ESPN's Public JSON
   - espn_scoreboards_URL = 'https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard'
   - espn_summaries_URL = 'https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/summary'
   - Data range: November 1-December 15,2026
   - Last collection date: December 15, 2026

## Repository Structure
```text
capstone_acc/
│
├── README.md
├── acc.db
├── DS2002 Capstone – ACC Reality Check.pdf
├── DS2002 Capstone – Getting Started Workflow.pdf
├── DS2002 Final Project Presentation.pptx
│
├── api/
    └── main.py
    └── requirements.txt
├── data/
    └── team_crosswalk.csv
    └── Torvik snapshots/
        └── torvik_2026-11-21.csv
        └── torvik_2026-11-22.csv
        └── torvik_2026-11-24.csv
        └── torvik_2026-11-28.csv
        └── torvik_2026-12-02.csv
        └── torvik_2026-12-05.csv
        └── torvik_2026-12-08.csv
        └── torvik_2026-12-11.csv
        └── torvik_2026-12-13.csv
        └── torvik_2026-12-14.csv
        └── torvik_2026-12-15.csv    
    └── raw/
        └── scoreboards/
        └── summaries/ 
│
└── notebooks/
    └── team_notebook.ipynb
    └── scratch/
        └── 2026-11-18 – Capstone Kickoff and First Pulls – Studio.ipynb
```

### File Descriptions

| File / Folder | Format | Description |
|---|---|---|
| `README.md` | Markdown | Project overview, team members, data sources, repository structure, file description, how to run, database tables, API, analytical and reflection questions, and presentation |
| `acc.db` | SQLite | Database used for the analysis and API |
| `DS2002 Capstone – ACC Reality Check.pdf` | PDF | Project instructions and requirements |
| `DS2002 Capstone – Getting Started Workflow.pdf` | PDF | Guide outlining the order of the work and providing hints for each step |
| `DS2002 Final Project Presentation.pptx` | PowerPoint | Presentation slides covering data sources, the Transform section, SQLite, API, and key visualizations and findings for all six analytical questions |
| `main.py` | Python | API implementation and routes |
| `requirements.txt` | Text | List of Python packages required to run the API |
| `team_crosswalk.csv` | CSV | Torvik-ESPN name crosswalk |
| `Torvik snapshots/` | Folder | Contains all 11 Torvik team ratings snapshots (CSV files) |
| `scoreboards/` | Folder | Contains all ESPN daily scoreboards from November 1 to December 15, 2026 (JSON files) |
| `summaries/` | Folder | Contains all collected ESPN game summaries (JSON files) |
| `team_notebook.ipynb` | Jupyter Notebook | Main Notebook containing Sources and Setup, Extract, Transform, SQLite, analytical questions, findings and visualizations, API, reflection questions and answers, and presentation link |
| `2026-11-18 – Capstone Kickoff and First Pulls – Studio.ipynb` | Jupyter Notebook | Team formation, repository setup, and initial data collection from both sources |


## How to Run
1. Clone or download this repository.
2. Open `notebooks/team_notebook.ipynb` in Google Colab or Jupyter Notebook.
3. Run the notebook from the main repository folder (`capstone_acc/`) to access the `data/` folder. The Data Setup section automatically clones the repository if needed.
4. Install the required Python libraries if they are not already available.
5. Select **Restart and Run All** to reproduce the data extraction, transformation, SQLite database creation, analytical results, visualizations, and API section.
   
By default, the notebook uses the saved ESPN JSON files to ensure reproducibility. To collect new ESPN data, set `UPDATE_ESPN = True` in the **ESPN Daily Scoreboards** section.

## Database Tables

The SQLite database (`acc.db`) contains the following six tables:
| Table | One row per | Description |
|---|---|---|
| `teams` | team | Team IDs, ESPN IDs, ESPN and Torvik team names, and ACC membership |
| `team_crosswalk` | source name | Mapping of ESPN and Torvik team names to team IDs |
| `ratings` | team per snapshot date | Torvik values for each collected snapshot date |
| `games` | game | Date, start time in UTC, home and away teams, both scores, and whether the
site was neutral |
| `team_games` | team per game | Points for and against, margin, the box score totals, and estimated
possessions |
| `player_games` | player per game | Minutes, points, rebounds, assists, steals, blocks, and turnovers |



## Live API and Routes
API_URL =  'https://simchak.pythonanywhere.com/docs'

The FastAPI application provides the following five GET routes:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/teams` | Retrieves all 18 ACC teams and their summaries. |
| GET | `/teams/{team}` | Retrieves detailed information and the last five games for a specific team. |
| GET | `/games?date=YYYY-MM-DD` | Retrieves games played on a specified date. |
| GET | `/matchup?a=...&b=...` | Compares two ACC teams using their available statistics and ratings. |
| GET | `/leaders?stat=points` | Retrieves player leaders for a selected statistic (points, rebounds, assists, steals, or blocks). |

## Analytical Questions

This project explores six analytical questions about team performance, strength of schedule, and individual player contributions across all 18 ACC teams.
| # | Focus | Analytical Question |
|---|---|---|
| 1 | Record versus rating | For each ACC team, compare its winning percentage in your games table with its efficiency margin in your newest ratings snapshot. Which teams have records that look better than the way they have played, and which teams look the other way around? If your game count for a team differs from the record in the Torvik file, find out why and explain it. |
| 2 | Strength of the opponents so far | Compute the average Barthag of the opponents each ACC team has played so far, using your own games and ratings tables, and report how many of each team's opponents had no rating. Rank the teams, then compare your ranking with Torvik's strength of schedule column and describe where the two disagree. |
| 3 | Close games and recent form | Count each team's close wins and close losses, defined as games decided by five points or fewer, and compute a rolling average of margin over each team's last five games with a window function. Which records depend on close wins, and which teams are trending up or down? |
| 4 | Pace and points per possession | From your box scores, compute possessions per game and points scored and allowed per 100 possessions for each team. Compare these raw values with Torvik's adjusted values. Teams that have played weak opponents usually look better on raw efficiency than on adjusted efficiency, so explain what the differences tell you. |
| 5 | Who carries each team | Find each team's leading scorer and the share of the team's points that player has scored. Which teams depend most on one player? You may extend this to rebounds, steals, or blocks. |
| 6 | Does the rating predict the winner? | For every game played after your first saved snapshot use the latest snapshot taken before the game to decide which team was the favorite, meaning the team with the higher Barthag. Report the share of games the favorite won and the number of games tested. A rating published after a game already reflects that game's result, which would make the favorite look more accurate than it was, so the date rule matters. This question only works if your team saves snapshots regularly from November 18 onward. |

## Reflection Questions

We answered the following reflection questions to evaluate our analyses and teamwork throughout this project.
| # | Focus | Reflection Question | Answer |
|---|---|---|---|
| 1 | The crosswalk | Which names failed to match, how did you fix them, and what would have happened to your answers if one ACC school had gone unmatched? |After normalizing team names by converting all names to lowercase, removing leading and trailing spaces, replacing “state” with “st,” removing periods and apostrophes, and replacing hyphens with spaces, we found that 10 ESPN team names failed to match with Torvik team names. These teams were Adams State, American University, Long Island University, Loyola Maryland, Miami, Ole Miss, SE Louisiana, Texas A&M-Corpus Christi, UAlbany, and UConn. To fix these unmatched names, we first searched for possible Torvik matches using keywords from each unmatched ESPN team name. For Adams State, no Torvik team names contained the word “Adams.” We found that Adams State is a Division II school, while the Torvik dataset only contains Division I teams. American University was listed as “American” in Torvik, Long Island University was listed as “LIU,” and Loyola Maryland was listed as “Loyola MD.” For Miami, we found two possible matches: “Miami FL” and “Miami OH.” We searched for the ESPN team ID 2390 on the ESPN website and confirmed that it referred to Miami FL. For Ole Miss, we found that it is the nickname for the University of Mississippi, which was listed as “Mississippi” in Torvik. SE Louisiana was listed as “Southeastern Louisiana,” and Texas A&M-Corpus Christi was listed as “Texas A&M Corpus Chris.” Finally, UAlbany and UConn were listed as “Albany” and “Connecticut,” respectively. Thus, we manually matched nine teams by creating a dictionary with the ESPN team IDs as keys and their corresponding Torvik team names as values. We decided to remove the unmatched team, Adams State, from the crosswalk because it is a Division II school and is not an ACC member. After this step, all remaining teams were successfully matched. If one ACC school had gone unmatched, our pipeline could have treated it as two different teams in the ESPN and Torvik datasets. We would not have been able to compare its winning percentage with its efficiency margin (Q1) or its raw efficiency with Torvik's adjusted efficiency (Q4). The missing rating could also have affected our calculations of average opponent Barthag (Q2) and reduced the number of games used to evaluate how well Torvik ratings predict game winners (Q6). As a result, our answers would have been incomplete and potentially inaccurate.|
| 2 | A Pipeline Decision | Choose one decision, such as how you handled unrated opponents, how you estimated possessions, or how you assigned game dates. What else could you have done, and how might your results have changed? | We identified one unrated opponent, Adams State, which is a Division II school and does not have a Torvik rating. We found one finished game against this opponent (California vs. Adams State). During the data transformation process, we decided to keep this game because the game result is still useful for calculating the total number of games played and each team’s win-loss record in our analysis. Another option would have been to remove the game against Adams State. If we had removed this game, California’s total number of games played would have decreased by one, changing its win-loss record and winning percentage in Q1. In Q2, its number of distinct opponents and unrated opponents would have decreased by one. We might have had different results for California’s close-game statistics and performance trend in Q3, possessions per game and raw offensive and defensive efficiency in Q4, and leading scorer and their share of team points in Q5. Therefore, we decided to keep this game so that our results could accurately reflect all the games California had played. |
| 3 | Trust | If your pipeline ran automatically every morning for the rest of the season, what would break first, and how would you find out? |If our pipeline ran automatically every morning for the rest of the season with ESPN data updates enabled, building the Torvik-ESPN crosswalk would likely break first. As more games are played, new opponents may appear in the ESPN data, and their team names may be written differently from those in the Torvik data. Our current `manual_matches` dictionary only includes the teams we have identified and manually matched so far, so new teams might remain unmatched. To identify this problem, we could check the number and names of unmatched ESPN teams after each run. In addition to our existing assert statements, we could add another assert statement to check for new unmatched ESPN teams after manual matching, excluding known unrated opponents. If any new unmatched teams were found, the pipeline would raise an error message listing their names. We would then need to inspect these team names, update our keyword list to find possible Torvik matches, and update our `manual_matches` dictionary. |
| 4 | Your numbers and Torvik's | Describe a place where your own calculation and Torvik's rating told different stories. Which did you believe, and why? | One place where our calculation told a different story from the Torvik ratings was regarding the strength of a team’s schedule. For example, our calculation of average opponent Barthag suggested that North Carolina was ranked second across the ACC for the toughest schedule. However, the Torvik strength of schedule ranking indicated that it was fourth, suggesting that it had an easier schedule than our ranking. Between the two rankings, we would believe our calculation over the Torvik ranking if solely evaluating the average strength of the opponents that a team faced, as it is a direct measurement of average opponent Barthag scores. However, one limitation of our approach would be that we used opponent ratins from the latest Torvik snapshot rather than their ratings at the time that each game was played. Since opponents could improve or decline in Barthag throughout the season, their current ratings may not represent the level of competition that North Carolina actually went up against during each game. Therefore, while we believe our calculation is useful for comparing the current average strength of opponents, Torvik's measure may provide a more comprehensive assessment of schedule difficulty, as the Torvik strength of schedule ranking may assess additional factors than our rankings. |
| 5 | Teamwork | How did your team divide the work, and what would you change with another week? | The team divided the workload by assigning different sections of the data pipeline and two research questions to each member. Xiangyu worked on downloading the Torvik CSV files, building the name crosswalk, filtering finished games, converting game times from UTC to Eastern time, and answering questions 1 and 6. Simi worked on creating the SQLite schema, loading the data into SQLite, developing the API, and answering questions 2 and 5. Eyram worked on downloading ESPN scoreboards and game summaries, processing game and player box scores, and answering questions 3 and 4. Each member was also responsible for creating one visualization, with Eyram creating an additional visualization. We also divided the reflection questions among team members. The team communicated through group chats and Zoom meetings to plan tasks, discuss challenges, and share progress. Members also sent reminders and checked in with one another to ensure everyone stayed on track. Although most assigned sections were completed independently, the team collaborated when addressing issues that affected the entire notebook. With an additional week, the team could have spent more time reviewing each other's code, testing the entire pipeline, and discussing the results collectively. This would have helped identify potential errors earlier, improve everyone's understanding of the overall project, and ensure consistency across the analysis and written explanations. |


## Presentation
presentation_link = 'https://drive.google.com/file/d/1PI5DZU1sFcxOEnBWP43fndhcllcBqEiK/view?usp=sharing'
