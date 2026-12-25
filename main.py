import csv
import secrets
import string
import os
import sys
from access_config import DEPARTMENT_ACCESS, DEFAULT_ACCESS

def read_employees(file_path):
    required = {"name", "department", "joining_date", "manager"}
    try:
        with open(file_path, newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            missing = required - set(reader.fieldnames or [])
            if missing:
                sys.exit(f"Error: missing columns: {', '.join(missing)}")
            return list(reader)
    except FileNotFoundError:
        sys.exit(f"Error: {file_path} not found")
    with open(file_path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        return list(reader)

def generate_email(name, used_emails):
    username = ".".join(name.lower().split())
    email = username + "@company.com"
    number = 2
    while email in used_emails:
        email = f"{username}{number}@company.com"
        number += 1
    used_emails.add(email)
    return email

def generate_password(length=12):
    symbols = "!#$%&*?"
    all_chars = string.ascii_letters + string.digits + symbols
    while True:
        password = "".join(secrets.choice(all_chars) for _ in range(length))
        if (any(c.islower() for c in password)
                and any(c.isupper() for c in password)
                and any(c.isdigit() for c in password)
                and any(c in symbols for c in password)):
            return password

def write_report(employees, file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    columns = ["name", "department", "joining_date", "manager", "email", "access"]
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(employees)

def write_emails(employees, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        for emp in employees:
            file.write(f"""Subject: Welcome to the company, {emp['name']}!

Hi {emp['name']},

Welcome to the {emp['department']} team! Your joining date is {emp['joining_date']}.

Email ID: {emp['email']}
Temporary password: {emp['temp_password']}
Your tools: {emp['access']}
Your manager: {emp['manager']}

Please change your password at first login.

Regards,
IT Team
----------------------------------------
""")

employees = read_employees("employees.csv")
used_emails = set()

for emp in employees:
    emp["email"] = generate_email(emp["name"], used_emails)
    emp["temp_password"] = generate_password()
    department = emp["department"].strip()
    tools = DEPARTMENT_ACCESS.get(department, DEFAULT_ACCESS)
    emp["access"] = ", ".join(tools)
    print(emp["email"], "|", emp["access"])

write_report(employees, "output/onboarding_report.csv")
print("Report saved in output folder")
write_emails(employees, "output/welcome_emails.txt")
print("Welcome email drafts saved")