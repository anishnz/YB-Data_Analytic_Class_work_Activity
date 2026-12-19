# MSE 803 Data Analytics – Class Work Activities

This repository has my Python class work for the course **MSE 803 Data Analytics** (Yoobee College, 2026).
The work is organised by week. Each question has its own `.py` file with the question, what to find,
a step-by-step algorithm, the code and the real output.

## Folder map

| Week | Topic | Folder | Colab |
|---|---|---|---|
| 1 | Introduction to Data Analytics (sales report with pandas) | [Week_1](Week_1) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_1/Week_1_Colab.ipynb) |
| 2 | Statistics, Linear Algebra and Machine Learning (26 questions) | [Week_2](Week_2) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_2/Week_2_Colab.ipynb) |
| 3 | Summary Statistics (mean, variance, SD) | [Week_3](Week_3) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_3/Week_3_Colab.ipynb) |
| 4 | Data Visualisation (World Happiness dataset) | [Week_4](Week_4) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_4/Week_4_Colab.ipynb) |
| 5 | Data Cleaning and Power BI style dashboards | [Week_5](Week_5) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/anishnz/YB-Data_Analytic_Class_work_Activity/blob/main/Week_5/Week_5_Colab.ipynb) |

Each week folder has:
- `README.md` – notes, the questions, steps and outputs
- `q*.py` – one Python file per question (Week 1: `index.py`)
- `run_all.py` – runs every question in order
- `WeekX_Colab.ipynb` – a notebook that runs in Google Colab
- data files (CSV / Excel) and a `charts/` folder where needed

## How to run on your computer

1. Install Python 3.10 or newer.
2. Clone the repository:
   ```bash
   git clone https://github.com/anishnz/YB-Data_Analytic_Class_work_Activity.git
   cd YB-Data_Analytic_Class_work_Activity
   ```
3. Install the libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. Go into a week folder and run the code:
   ```bash
   cd Week_4
   python run_all.py                     # all questions
   python q1_highest_lowest_vs_average.py # one question
   ```

## How to run in Google Colab

1. Click an **Open in Colab** badge in the table above.
2. Choose **Runtime → Run all**.
3. The first cell downloads this repository, so the data files load without any upload.

## Tools

Python, pandas, NumPy, Matplotlib, Seaborn, SciPy, scikit-learn, openpyxl.

## Licence

This project uses the [MIT License](LICENSE).
