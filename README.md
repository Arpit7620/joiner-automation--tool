# Joiner Automation Tool

A Python tool that automates basic IT onboarding tasks for new employees.

## Features
- Reads new joiner data from a CSV file
- Generates company email IDs and handles duplicate names
- Generates random temporary passwords using the `secrets` module
- Assigns tools based on department
- Creates an onboarding report (without passwords)
- Creates welcome email drafts
- Shows clear errors for a missing file or missing columns

## How to Run
Requires Python 3. No external libraries needed.

```
python main.py
```

## Project Structure
- `main.py` - main logic
- `access_config.py` - department access rules
- `employees.csv` - sample input data
- `output/` - generated files (ignored by Git)

## Limitations
- Simulation only: no real accounts are created and no emails are sent
- Duplicate emails are checked only within the current CSV file
- Passwords are saved in plain text in the email drafts, for demo only