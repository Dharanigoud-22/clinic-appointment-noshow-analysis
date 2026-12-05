import csv
from datetime import datetime


def parse_date(date_str):
    return datetime.strptime(date_str.strip(), "%Y-%m-%d").date()


def lead_time_bucket(days):
    if days == 0:
        return "Same Day"
    elif 1 <= days <= 7:
        return "1-7 Days"
    elif 8 <= days <= 30:
        return "8-30 Days"
    else:
        return ">30 Days"


def clean_data(input_path="data/raw_appointments.csv", output_path="data/cleaned_appointments.csv"):
    cleaned_rows = []
    skipped_count = 0
    fixed_dept_count = 0
    inverted_date_count = 0

    with open(input_path, mode="r", newline="", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)

        for row in reader:
            raw_dept = (row.get("Department") or "").strip()
            if not raw_dept:
                skipped_count += 1
                continue
            clean_dept = raw_dept.title()
            if clean_dept != raw_dept:
                fixed_dept_count += 1

            raw_age = (row.get("Age") or "").strip()
            try:
                age = int(raw_age)
                if age < 0 or age > 115:
                    skipped_count += 1
                    continue
            except ValueError:
                skipped_count += 1
                continue

            try:
                sched_date = parse_date(row["Scheduled_Date"])
                appt_date = parse_date(row["Appointment_Date"])
            except (KeyError, ValueError):
                skipped_count += 1
                continue

            lead_days = (appt_date - sched_date).days
            if lead_days < 0:
                inverted_date_count += 1
                lead_days = 0

            cleaned_rows.append({
                "Appointment_ID": row["Appointment_ID"].strip(),
                "Patient_ID": row["Patient_ID"].strip(),
                "Age": age,
                "Gender": row["Gender"].strip().upper(),
                "Department": clean_dept,
                "Scheduled_Date": sched_date.isoformat(),
                "Appointment_Date": appt_date.isoformat(),
                "Lead_Time_Days": lead_days,
                "Lead_Time_Bucket": lead_time_bucket(lead_days),
                "SMS_Reminder": int((row.get("SMS_Reminder") or "0").strip()),
                "No_Show": row["No_Show"].strip().capitalize(),
            })

    fieldnames = [
        "Appointment_ID",
        "Patient_ID",
        "Age",
        "Gender",
        "Department",
        "Scheduled_Date",
        "Appointment_Date",
        "Lead_Time_Days",
        "Lead_Time_Bucket",
        "SMS_Reminder",
        "No_Show",
    ]

    with open(output_path, mode="w", newline="", encoding="utf-8") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned_rows)

    print(f"Cleaned rows saved: {len(cleaned_rows)}")
    print(f"Skipped bad/missing rows: {skipped_count}")
    print(f"Standardized department names: {fixed_dept_count}")
    print(f"Adjusted inverted schedule dates: {inverted_date_count}")


if __name__ == "__main__":
    clean_data()
