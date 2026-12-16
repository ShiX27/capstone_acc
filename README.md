# capstone_acc

## Project Overview

## Contributors
Simi Chakravarty, Xiangyu Shi, Eyram Golo

| # | Analysis Question | Focus |
|---|---|---|

## Reflection Questions
We also answered these reflection questions to evaluate our analyses and teamwork throughout this project.

| # | Reflection Question | Focus | Answer |
|---|---|---|---|

## API
API_URL = 'https://simchak.pythonanywhere.com/docs'

## Repository Structure
```text
capstone_acc/
│
├── Capstone Project Presentation.pptx
├── README.md
│
├── data/
│
└── notebooks/
    └── team_notebook.ipynb
    └── scratch/
```

### File Descriptions

| File | Format | Description |
|---|---|---|

## How to Run
1. Clone or download this repository.
2. Open `notebooks/team_notebook.ipynb` in Google Colab or Jupyter Notebook.
3. Make sure the notebook can access the `data/` folder in the repository. The Data Setup section automatically clones the repository if the data folder is not available.
4. Install the required Python libraries if they are not already available.
5. Select **Restart and Run All** to reproduce the data extraction, transformation, SQLite database creation, question analyses, visualizations, and API section.
   
By default, the notebook uses the saved ESPN JSON files to ensure reproducibility. To collect new ESPN data, set `UPDATE_ESPN = True` in the **ESPN Daily Scoreboards** section.
