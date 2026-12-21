\# CS-117 Open-Ended Lab Report — Campus Helpdesk



\## 1. Data Cleaning (`devices\_raw.csv` -> `devices\_clean.csv`)

\- Cleaned raw device inventory records and saved the standardized output to `devices\_clean.csv`.

\- Briefly note what you fixed (e.g., missing values, formatting, duplicates, inconsistent casing).



\## 2. Database \& SQL Queries (`helpdesk.db`, `queries.sql`)

\- Loaded `devices\_clean.csv` into SQLite (`helpdesk.db`).

\- Executed verification queries saved in `queries.sql`.

\- Screenshots stored in `screenshots/` (add exact filenames if you have them).



\## 3. Backup Estimator (`backup\_estimator.py`)

Implements input validation (`while` loops + `try/except`), unit conversion (`1 GB = 1024 MB`), transfer-time categorization (`short` / `moderate` / `long`), a backup-copies multiplier, and a low-space warning (`< 10%` remaining).



\### Test Cases

| Test Case | Inputs | Expected Outcome | Actual Output |

| :--- | :--- | :--- | :--- |

| Normal fit | 2 files, 1 copy, 8 GB, 512 Mbps, 512 MB + 512 MB | 1024.00 MB, 16.00 s (`short`), `FITS`, 7.00 GB left | Matches |

| Low-space warning | 1 file, 2 copies, 1 GB, 512 Mbps, 500 MB | 1000.00 MB (`0.98` GB), `FITS`, warning triggered | Fill in result |

| Overflow | Large files exceeding available GB | `DOES NOT FIT`, shortfall reported | Fill in result |

| Invalid input | `0`, `-5`, or `abc` | Error message, re-prompts without crashing | Fill in result |



\## 4. Git \& GitHub Workflow

\- Initialized local Git repo on `main` and pushed core files to GitHub (`campus-helpdesk`).

\- Created feature branch `feat/backup-copies-warning` to add the backup-copies multiplier and low-space warning.

\- Committed and pushed the branch, opened a Pull Request on GitHub, and merged it into `main`.

\- Pulled the updated `main` branch locally before adding this report.

