-- ============================================
-- TRAFFIC CONGESTION DATABASE - COMMON QUERIES
-- ============================================

USE traffic_db;

-- ============================================
-- 1. BASIC DATA RETRIEVAL QUERIES
-- ============================================

-- Get all traffic data
SELECT * FROM traffic_data LIMIT 100;

-- Get recent traffic records (last 24 hours)
SELECT 
    date_time,
    traffic_volume,
    weather_main,
    temp,
    holiday
FROM traffic_data
WHERE date_time >= DATE_SUB(NOW(), INTERVAL 24 HOUR)
ORDER BY date_time DESC;

-- Get traffic data for specific date
SELECT * FROM traffic_data
WHERE DATE(date_time) = '2023-12-25'
ORDER BY date_time;

-- Count total records
SELECT COUNT(*) as total_records FROM traffic_data;

-- ============================================
-- 2. HOURLY TRAFFIC ANALYSIS
-- ============================================

-- Average traffic by hour of day
SELECT 
    HOUR(date_time) as hour,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    ROUND(MIN(traffic_volume), 0) as min_traffic,
    ROUND(MAX(traffic_volume), 0) as max_traffic,
    COUNT(*) as record_count
FROM traffic_data
GROUP BY HOUR(date_time)
ORDER BY hour;

-- Peak traffic hours
SELECT 
    HOUR(date_time) as hour,
    ROUND(AVG(traffic_volume), 0) as avg_traffic
FROM traffic_data
GROUP BY HOUR(date_time)
ORDER BY avg_traffic DESC
LIMIT 5;

-- Rush hour traffic (7-9 AM and 4-7 PM)
SELECT 
    HOUR(date_time) as hour,
    ROUND(AVG(traffic_volume), 0) as avg_traffic
FROM traffic_data
WHERE HOUR(date_time) BETWEEN 7 AND 9
   OR HOUR(date_time) BETWEEN 16 AND 19
GROUP BY HOUR(date_time)
ORDER BY hour;

-- ============================================
-- 3. DAILY TRAFFIC ANALYSIS
-- ============================================

-- Average traffic by day of week
SELECT 
    DAYNAME(date_time) as day_name,
    DAYOFWEEK(date_time) as day_number,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    COUNT(*) as record_count
FROM traffic_data
GROUP BY day_name, day_number
ORDER BY day_number;

-- Weekday vs Weekend comparison
SELECT 
    CASE 
        WHEN DAYOFWEEK(date_time) IN (1, 7) THEN 'Weekend'
        ELSE 'Weekday'
    END as day_type,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    ROUND(MIN(traffic_volume), 0) as min_traffic,
    ROUND(MAX(traffic_volume), 0) as max_traffic
FROM traffic_data
GROUP BY day_type;

-- Daily traffic summary
SELECT 
    DATE(date_time) as date,
    DAYNAME(date_time) as day,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    ROUND(MIN(traffic_volume), 0) as min_traffic,
    ROUND(MAX(traffic_volume), 0) as max_traffic
FROM traffic_data
GROUP BY DATE(date_time), DAYNAME(date_time)
ORDER BY date DESC
LIMIT 30;

-- ============================================
-- 4. MONTHLY TRAFFIC ANALYSIS
-- ============================================

-- Average traffic by month
SELECT 
    YEAR(date_time) as year,
    MONTHNAME(date_time) as month,
    MONTH(date_time) as month_number,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    COUNT(*) as record_count
FROM traffic_data
GROUP BY year, month, month_number
ORDER BY year, month_number;

-- Seasonal traffic patterns
SELECT 
    CASE 
        WHEN MONTH(date_time) IN (12, 1, 2) THEN 'Winter'
        WHEN MONTH(date_time) IN (3, 4, 5) THEN 'Spring'
        WHEN MONTH(date_time) IN (6, 7, 8) THEN 'Summer'
        ELSE 'Fall'
    END as season,
    ROUND(AVG(traffic_volume), 0) as avg_traffic
FROM traffic_data
GROUP BY season
ORDER BY avg_traffic DESC;

-- ============================================
-- 5. WEATHER IMPACT ANALYSIS
-- ============================================

-- Average traffic by weather condition
SELECT 
    weather_main,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    COUNT(*) as occurrences
FROM traffic_data
GROUP BY weather_main
ORDER BY avg_traffic DESC;

-- Traffic during rain vs clear weather
SELECT 
    CASE 
        WHEN weather_main = 'Rain' THEN 'Rainy'
        WHEN weather_main = 'Snow' THEN 'Snowy'
        WHEN weather_main = 'Clear' THEN 'Clear'
        ELSE 'Other'
    END as weather_type,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    COUNT(*) as record_count
FROM traffic_data
GROUP BY weather_type
ORDER BY avg_traffic DESC;

-- Traffic by temperature range
SELECT 
    CASE 
        WHEN temp < 273.15 THEN 'Below Freezing (<0°C)'
        WHEN temp < 283.15 THEN 'Cold (0-10°C)'
        WHEN temp < 293.15 THEN 'Mild (10-20°C)'
        WHEN temp < 303.15 THEN 'Warm (20-30°C)'
        ELSE 'Hot (>30°C)'
    END as temp_range,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    COUNT(*) as record_count
FROM traffic_data
GROUP BY temp_range
ORDER BY avg_traffic DESC;

-- ============================================
-- 6. HOLIDAY IMPACT ANALYSIS
-- ============================================

-- Holiday vs Non-holiday traffic
SELECT 
    CASE 
        WHEN holiday = 'None' THEN 'Regular Day'
        ELSE 'Holiday'
    END as day_type,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    COUNT(*) as record_count
FROM traffic_data
GROUP BY day_type;

-- Traffic on specific holidays
SELECT 
    holiday,
    DATE(date_time) as date,
    ROUND(AVG(traffic_volume), 0) as avg_traffic
FROM traffic_data
WHERE holiday != 'None'
GROUP BY holiday, DATE(date_time)
ORDER BY date;

-- ============================================
-- 7. CONGESTION LEVEL ANALYSIS
-- ============================================

-- Traffic distribution by congestion level
SELECT 
    CASE 
        WHEN traffic_volume < 2000 THEN 'Low'
        WHEN traffic_volume < 4000 THEN 'Medium'
        ELSE 'High'
    END as congestion_level,
    COUNT(*) as count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM traffic_data), 2) as percentage
FROM traffic_data
GROUP BY congestion_level
ORDER BY count DESC;

-- High congestion hours
SELECT 
    HOUR(date_time) as hour,
    COUNT(*) as high_congestion_count
FROM traffic_data
WHERE traffic_volume >= 4000
GROUP BY HOUR(date_time)
ORDER BY high_congestion_count DESC;

-- ============================================
-- 8. TIME SERIES QUERIES
-- ============================================

-- Traffic trend over time (daily averages)
SELECT 
    DATE(date_time) as date,
    ROUND(AVG(traffic_volume), 0) as avg_traffic
FROM traffic_data
GROUP BY DATE(date_time)
ORDER BY date;

-- Hourly traffic for a specific day
SELECT 
    HOUR(date_time) as hour,
    ROUND(AVG(traffic_volume), 0) as avg_traffic
FROM traffic_data
WHERE DATE(date_time) = '2023-06-15'
GROUP BY HOUR(date_time)
ORDER BY hour;

-- Week-over-week comparison
SELECT 
    YEARWEEK(date_time) as week,
    ROUND(AVG(traffic_volume), 0) as avg_traffic
FROM traffic_data
GROUP BY YEARWEEK(date_time)
ORDER BY week;

-- ============================================
-- 9. PREDICTION QUERIES
-- ============================================

-- Get all predictions
SELECT * FROM predictions 
ORDER BY prediction_date DESC 
LIMIT 100;

-- Predictions accuracy (when actual data exists)
SELECT 
    model_used,
    COUNT(*) as prediction_count,
    ROUND(AVG(ABS(predicted_traffic - actual_traffic)), 2) as avg_error,
    ROUND(AVG(predicted_traffic), 0) as avg_predicted,
    ROUND(AVG(actual_traffic), 0) as avg_actual
FROM predictions
WHERE actual_traffic IS NOT NULL
GROUP BY model_used;

-- Recent predictions by congestion level
SELECT 
    congestion_level,
    COUNT(*) as count,
    ROUND(AVG(predicted_traffic), 0) as avg_traffic
FROM predictions
WHERE prediction_date >= DATE_SUB(NOW(), INTERVAL 7 DAY)
GROUP BY congestion_level;

-- Predictions for specific hour
SELECT 
    prediction_date,
    predicted_traffic,
    congestion_level,
    model_used
FROM predictions
WHERE HOUR(prediction_date) = 17  -- 5 PM
ORDER BY prediction_date DESC
LIMIT 20;

-- ============================================
-- 10. DATA QUALITY CHECKS
-- ============================================

-- Check for missing values
SELECT 
    COUNT(*) as total_records,
    SUM(CASE WHEN traffic_volume IS NULL THEN 1 ELSE 0 END) as missing_traffic,
    SUM(CASE WHEN temp IS NULL THEN 1 ELSE 0 END) as missing_temp,
    SUM(CASE WHEN weather_main IS NULL THEN 1 ELSE 0 END) as missing_weather
FROM traffic_data;

-- Check for duplicate timestamps
SELECT 
    date_time,
    COUNT(*) as count
FROM traffic_data
GROUP BY date_time
HAVING COUNT(*) > 1;

-- Check data range
SELECT 
    MIN(date_time) as earliest_date,
    MAX(date_time) as latest_date,
    DATEDIFF(MAX(date_time), MIN(date_time)) as days_of_data
FROM traffic_data;

-- Outlier detection (traffic volume)
SELECT 
    date_time,
    traffic_volume,
    weather_main,
    HOUR(date_time) as hour
FROM traffic_data
WHERE traffic_volume > (
    SELECT AVG(traffic_volume) + 3 * STDDEV(traffic_volume)
    FROM traffic_data
)
ORDER BY traffic_volume DESC
LIMIT 50;

-- ============================================
-- 11. REPORTING QUERIES
-- ============================================

-- Executive Summary Report
SELECT 
    COUNT(*) as total_records,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    ROUND(MIN(traffic_volume), 0) as min_traffic,
    ROUND(MAX(traffic_volume), 0) as max_traffic,
    ROUND(STDDEV(traffic_volume), 0) as std_dev
FROM traffic_data;

-- Daily Report (for today)
SELECT 
    HOUR(date_time) as hour,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    weather_main,
    ROUND(AVG(temp) - 273.15, 1) as avg_temp_celsius
FROM traffic_data
WHERE DATE(date_time) = CURDATE()
GROUP BY HOUR(date_time), weather_main
ORDER BY hour;

-- Top 10 busiest days
SELECT 
    DATE(date_time) as date,
    DAYNAME(date_time) as day,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    ROUND(MAX(traffic_volume), 0) as peak_traffic
FROM traffic_data
GROUP BY DATE(date_time), DAYNAME(date_time)
ORDER BY avg_traffic DESC
LIMIT 10;

-- Bottom 10 quietest days
SELECT 
    DATE(date_time) as date,
    DAYNAME(date_time) as day,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    weather_main
FROM traffic_data
GROUP BY DATE(date_time), DAYNAME(date_time), weather_main
ORDER BY avg_traffic ASC
LIMIT 10;

-- ============================================
-- 12. ADVANCED ANALYTICS
-- ============================================

-- Hour-by-hour comparison (this week vs last week)
SELECT 
    HOUR(a.date_time) as hour,
    ROUND(AVG(a.traffic_volume), 0) as this_week,
    ROUND(AVG(b.traffic_volume), 0) as last_week,
    ROUND(AVG(a.traffic_volume) - AVG(b.traffic_volume), 0) as difference
FROM traffic_data a
LEFT JOIN traffic_data b 
    ON HOUR(a.date_time) = HOUR(b.date_time)
    AND DATE(a.date_time) = DATE_ADD(DATE(b.date_time), INTERVAL 7 DAY)
WHERE YEARWEEK(a.date_time) = YEARWEEK(NOW())
GROUP BY HOUR(a.date_time)
ORDER BY hour;

-- Correlation: Temperature vs Traffic
SELECT 
    ROUND((temp - 273.15) / 5) * 5 as temp_range_celsius,
    ROUND(AVG(traffic_volume), 0) as avg_traffic,
    COUNT(*) as sample_size
FROM traffic_data
GROUP BY temp_range_celsius
ORDER BY temp_range_celsius;

-- ============================================
-- 13. USEFUL VIEWS (Already created in schema.sql)
-- ============================================

-- View: Hourly averages
SELECT * FROM v_hourly_avg_traffic;

-- View: Daily summary
SELECT * FROM v_daily_traffic_summary LIMIT 30;

-- View: Recent predictions
SELECT * FROM v_recent_predictions;

-- ============================================
-- 14. DELETE/CLEANUP QUERIES (USE WITH CAUTION)
-- ============================================

-- Delete old predictions (older than 30 days)
-- DELETE FROM predictions 
-- WHERE created_at < DATE_SUB(NOW(), INTERVAL 30 DAY);

-- Delete test data
-- DELETE FROM predictions 
-- WHERE model_used = 'test';

-- ============================================
-- 15. BACKUP QUERIES
-- ============================================

-- Export data to CSV (run from command line)
-- SELECT * FROM traffic_data 
-- INTO OUTFILE '/tmp/traffic_backup.csv'
-- FIELDS TERMINATED BY ','
-- ENCLOSED BY '"'
-- LINES TERMINATED BY '\n';

-- ============================================
-- END OF QUERIES
-- ============================================