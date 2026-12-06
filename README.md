https://public.tableau.com:9443/views/ClinicAppointmentNo-ShowAnalysis/Dashboard1?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link
# Clinic Appointment No-Show Analysis

An end-to-end healthcare data analytics project investigating the operational drivers behind patient appointment no-shows using **Python**, **SQL**, and **Tableau Public**.

---

## Business Problem
Missed clinic appointments disrupt physician schedules, increase patient wait times, and cause preventable revenue loss. This project analyzes outpatient appointment records to identify how **booking lead time**, **clinical department**, and **SMS reminders** impact patient attendance—and translates those findings into actionable scheduling recommendations.

---

## Repository Structure
```text
clinic-appointment-noshow-analysis/
├── data/
│   ├── raw_appointments.csv        # Original uncleaned appointment records
│   └── cleaned_appointments.csv    # Standardized dataset ready for analysis & BI
├── clean_appointments.py           # Python script for data cleaning & feature engineering
├── analysis_queries.sql            # SQL queries for KPIs and cohort breakdowns
├── dashboard.png                   # Tableau Public dashboard preview
└── README.md                       # Project documentation and findings
