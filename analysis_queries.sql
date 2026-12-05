-- Clinic Appointment No-Show Analysis Queries
-- Assumes a table named `appointments` loaded from `data/cleaned_appointments.csv`

-- 1. Overall No-Show Rate (%)
SELECT
    COUNT(*) AS total_appointments,
    SUM(CASE WHEN No_Show = 'Yes' THEN 1 ELSE 0 END) AS total_noshows,
    ROUND(
        100.0 * SUM(CASE WHEN No_Show = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS noshow_rate_pct
FROM appointments;

-- 2. No-Show Rate by Clinic Department
SELECT
    Department,
    COUNT(*) AS total_appointments,
    SUM(CASE WHEN No_Show = 'Yes' THEN 1 ELSE 0 END) AS noshow_count,
    ROUND(
        100.0 * SUM(CASE WHEN No_Show = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS noshow_rate_pct
FROM appointments
GROUP BY Department
ORDER BY noshow_rate_pct DESC;

-- 3. Impact of SMS Reminders on No-Shows
SELECT
    SMS_Reminder,
    COUNT(*) AS total_appointments,
    SUM(CASE WHEN No_Show = 'Yes' THEN 1 ELSE 0 END) AS noshow_count,
    ROUND(
        100.0 * SUM(CASE WHEN No_Show = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS noshow_rate_pct
FROM appointments
GROUP BY SMS_Reminder
ORDER BY SMS_Reminder;

-- 4. No-Show Rate by Booking Lead Time Bucket
SELECT
    Lead_Time_Bucket,
    COUNT(*) AS total_appointments,
    SUM(CASE WHEN No_Show = 'Yes' THEN 1 ELSE 0 END) AS noshow_count,
    ROUND(
        100.0 * SUM(CASE WHEN No_Show = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS noshow_rate_pct
FROM appointments
GROUP BY Lead_Time_Bucket
ORDER BY noshow_rate_pct DESC;
