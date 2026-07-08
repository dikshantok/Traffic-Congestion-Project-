-- ============================================
-- TRAFFIC CONGESTION DATABASE SCHEMA
-- ============================================

-- Drop database if exists (for fresh start)
DROP DATABASE IF EXISTS traffic_congestion_db;

-- Create database
CREATE DATABASE traffic_congestion_db;
USE traffic_congestion_db;

-- ============================================
-- TABLE 1: Raw Traffic Data
-- ============================================
CREATE TABLE traffic_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date_time DATETIME NOT NULL,
    holiday VARCHAR(50),
    temp DECIMAL(6, 2),
    rain_1h DECIMAL(6, 2),
    snow_1h DECIMAL(6, 2),
    clouds_all INT,
    weather_main VARCHAR(50),
    weather_description VARCHAR(100),
    traffic_volume INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_datetime (date_time),
    INDEX idx_traffic (traffic_volume)
) ENGINE=InnoDB;

-- ============================================
-- TABLE 2: Feature-Engineered Data
-- ============================================
CREATE TABLE traffic_features (
    id INT AUTO_INCREMENT PRIMARY KEY,
    date_time DATETIME NOT NULL,
    hour INT,
    day_of_week INT,
    month INT,
    is_weekend TINYINT(1),
    is_rush_hour TINYINT(1),
    hour_sin DECIMAL(10, 6),
    hour_cos DECIMAL(10, 6),
    day_sin DECIMAL(10, 6),
    day_cos DECIMAL(10, 6),
    traffic_lag_1h INT,
    traffic_lag_24h INT,
    traffic_rolling_mean_3h DECIMAL(10, 2),
    temp_celsius DECIMAL(6, 2),
    bad_weather TINYINT(1),
    traffic_volume INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_datetime (date_time)
) ENGINE=InnoDB;

-- ============================================
-- TABLE 3: Model Predictions
-- ============================================
CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    prediction_date DATETIME NOT NULL,
    predicted_traffic INT NOT NULL,
    actual_traffic INT,
    congestion_level VARCHAR(20),
    model_used VARCHAR(50),
    confidence_score DECIMAL(5, 2),
    features_json TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_pred_date (prediction_date)
) ENGINE=InnoDB;

-- ============================================
-- TABLE 4: Model Performance Metrics
-- ============================================
CREATE TABLE model_metrics (
    id INT AUTO_INCREMENT PRIMARY KEY,
    model_name VARCHAR(50) NOT NULL,
    mae DECIMAL(10, 2),
    rmse DECIMAL(10, 2),
    r2_score DECIMAL(5, 4),
    training_date DATE,
    training_samples INT,
    test_samples INT,
    is_active TINYINT(1) DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ============================================
-- TABLE 5: System Logs
-- ============================================
CREATE TABLE system_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    log_type VARCHAR(50),
    message TEXT,
    details JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_log_type (log_type),
    INDEX idx_created (created_at)
) ENGINE=InnoDB;

-- ============================================
-- INSERT SAMPLE DATA
-- ============================================

-- Sample log entry
INSERT INTO system_logs (log_type, message, details) VALUES
('SYSTEM', 'Database initialized', '{"status": "success", "tables": 5}');

-- ============================================
-- VIEWS FOR COMMON QUERIES
-- ============================================

-- View: Hourly Average Traffic
CREATE VIEW v_hourly_avg_traffic AS
SELECT 
    HOUR(date_time) as hour,
    AVG(traffic_volume) as avg_traffic,
    COUNT(*) as record_count
FROM traffic_data
GROUP BY HOUR(date_time)
ORDER BY hour;

-- View: Daily Traffic Summary
CREATE VIEW v_daily_traffic_summary AS
SELECT 
    DATE(date_time) as date,
    AVG(traffic_volume) as avg_traffic,
    MIN(traffic_volume) as min_traffic,
    MAX(traffic_volume) as max_traffic,
    DAYNAME(date_time) as day_name
FROM traffic_data
GROUP BY DATE(date_time), DAYNAME(date_time)
ORDER BY date DESC;

-- View: Recent Predictions
CREATE VIEW v_recent_predictions AS
SELECT 
    prediction_date,
    predicted_traffic,
    actual_traffic,
    congestion_level,
    model_used,
    ABS(predicted_traffic - actual_traffic) as error,
    created_at
FROM predictions
WHERE actual_traffic IS NOT NULL
ORDER BY created_at DESC
LIMIT 100;

-- ============================================
-- STORED PROCEDURES
-- ============================================

DELIMITER //

-- Procedure: Get Traffic Stats for Date Range
CREATE PROCEDURE sp_get_traffic_stats(
    IN start_dt DATETIME,
    IN end_dt DATETIME
)
BEGIN
    SELECT 
        COUNT(*) as total_records,
        AVG(traffic_volume) as avg_traffic,
        MIN(traffic_volume) as min_traffic,
        MAX(traffic_volume) as max_traffic,
        STDDEV(traffic_volume) as std_traffic
    FROM traffic_data
    WHERE date_time BETWEEN start_dt AND end_dt;
END //

-- Procedure: Insert Prediction
CREATE PROCEDURE sp_insert_prediction(
    IN p_date DATETIME,
    IN p_traffic INT,
    IN p_level VARCHAR(20),
    IN p_model VARCHAR(50),
    IN p_confidence DECIMAL(5,2),
    IN p_features TEXT
)
BEGIN
    INSERT INTO predictions (
        prediction_date, 
        predicted_traffic, 
        congestion_level, 
        model_used, 
        confidence_score, 
        features_json
    ) VALUES (
        p_date, 
        p_traffic, 
        p_level, 
        p_model, 
        p_confidence, 
        p_features
    );
    
    SELECT LAST_INSERT_ID() as prediction_id;
END //

DELIMITER ;

-- ============================================
-- GRANT PERMISSIONS (adjust username as needed)
-- ============================================

-- CREATE USER 'traffic_user'@'localhost' IDENTIFIED BY 'traffic123';
-- GRANT ALL PRIVILEGES ON traffic_congestion_db.* TO 'traffic_user'@'localhost';
-- FLUSH PRIVILEGES;

-- ============================================
PRINT "✅ Database schema created successfully!";
-- ============================================