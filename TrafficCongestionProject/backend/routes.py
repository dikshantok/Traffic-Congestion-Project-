"""
API Routes
Defines all endpoints for the traffic prediction system
"""

from flask import Blueprint, request, jsonify
import joblib
import json
from datetime import datetime
from utils import prepare_features, get_congestion_level
from config import MODEL_PATH, METADATA_PATH
import db_manager

# Create Blueprint
api = Blueprint('api', __name__)

# Load model and metadata
try:
    model = joblib.load(MODEL_PATH)
    with open(METADATA_PATH, 'r') as f:
        metadata = json.load(f)
    print(f"✅ Model loaded: {metadata['best_model']}")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None
    metadata = {}

# ============================================
# HOME & INFO ROUTES
# ============================================

@api.route('/', methods=['GET'])
def home():
    """
    API home endpoint
    """
    return jsonify({
        'message': 'Traffic Congestion Prediction API',
        'version': '1.0',
        'status': 'Running',
        'model': metadata.get('best_model', 'Unknown'),
        'r2_score': metadata.get('r2_score', 0),
        'endpoints': {
            '/': 'API information',
            '/predict': 'Make traffic prediction (POST)',
            '/model-info': 'Get model details',
            '/statistics': 'Get traffic statistics',
            '/hourly-averages': 'Get 24-hour averages',
            '/predictions': 'Get recent predictions',
            '/congestion-distribution': 'Get congestion levels',
            '/weather-impact': 'Get weather impact on traffic',
            '/health': 'Database health check'
        }
    }), 200

@api.route('/model-info', methods=['GET'])
def model_info():
    """
    Get detailed model information
    """
    if not metadata:
        return jsonify({'error': 'Model metadata not available'}), 500
    
    return jsonify({
        'model_name': metadata.get('best_model'),
        'r2_score': metadata.get('r2_score'),
        'mae': metadata.get('mae'),
        'rmse': metadata.get('rmse'),
        'training_samples': metadata.get('training_samples'),
        'test_samples': metadata.get('test_samples'),
        'features_count': len(metadata.get('features', [])),
        'features': metadata.get('features', [])
    }), 200

# ============================================
# PREDICTION ROUTE
# ============================================

@api.route('/predict', methods=['POST'])
def predict():
    """
    Make traffic prediction
    
    Expected JSON body:
    {
        "date_time": "2024-01-15 17:00:00",
        "temp_celsius": 15,
        "weather_main_encoded": 0,
        "clouds_all": 50,
        "bad_weather": 0
    }
    """
    try:
        # Get request data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        if 'date_time' not in data:
            return jsonify({'error': 'date_time is required'}), 400
        
        # Prepare features
        features = prepare_features(data, metadata.get('features', []))
        
        # Make prediction
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        prediction = model.predict(features)[0]
        prediction = int(prediction)
        
        # Get congestion level
        congestion = get_congestion_level(prediction)
        
        # Calculate confidence score (simplified)
        r2_score = metadata.get('r2_score', 0)
        confidence = min(95, int(r2_score * 100))
        
        # Prepare response
        response = {
            'predicted_traffic': prediction,
            'congestion_level': congestion,
            'model': metadata.get('best_model'),
            'date_time': data['date_time'],
            'confidence_score': confidence,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Save prediction to database
        try:
            prediction_data = {
                'prediction_date': data['date_time'],
                'predicted_traffic': prediction,
                'congestion_level': congestion,
                'model_used': metadata.get('best_model'),
                'confidence_score': confidence,
                'features': data
            }
            db_manager.insert_prediction(prediction_data)
        except Exception as db_error:
            print(f"⚠️ Database save failed: {db_error}")
            # Continue anyway - prediction still works
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({
            'error': 'Prediction failed',
            'message': str(e)
        }), 500

# ============================================
# BATCH PREDICTION ROUTE
# ============================================

@api.route('/predict-batch', methods=['POST'])
def predict_batch():
    """
    Make predictions for multiple timestamps
    
    Expected JSON body:
    {
        "predictions": [
            {"date_time": "2024-01-15 08:00:00", "temp_celsius": 15, ...},
            {"date_time": "2024-01-15 09:00:00", "temp_celsius": 16, ...}
        ]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'predictions' not in data:
            return jsonify({'error': 'predictions array required'}), 400
        
        predictions_input = data['predictions']
        results = []
        
        for item in predictions_input:
            features = prepare_features(item, metadata.get('features', []))
            prediction = model.predict(features)[0]
            prediction = int(prediction)
            congestion = get_congestion_level(prediction)
            
            results.append({
                'date_time': item['date_time'],
                'predicted_traffic': prediction,
                'congestion_level': congestion
            })
        
        return jsonify({
            'count': len(results),
            'predictions': results
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# DATABASE QUERY ROUTES
# ============================================

@api.route('/statistics', methods=['GET'])
def get_statistics():
    """
    Get overall traffic statistics
    """
    try:
        stats = db_manager.get_statistics()
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/hourly-averages', methods=['GET'])
def get_hourly_averages():
    """
    Get average traffic for each hour (0-23)
    """
    try:
        averages = db_manager.get_hourly_averages()
        return jsonify({
            'count': len(averages),
            'data': averages
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/hour/<int:hour>', methods=['GET'])
def get_hour_stats(hour):
    """
    Get statistics for specific hour
    """
    if hour < 0 or hour > 23:
        return jsonify({'error': 'Hour must be between 0 and 23'}), 400
    
    try:
        stats = db_manager.get_traffic_by_hour(hour)
        if stats:
            return jsonify(stats), 200
        else:
            return jsonify({'error': 'No data found for this hour'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/predictions', methods=['GET'])
def get_predictions():
    """
    Get recent predictions
    Query params: ?limit=50
    """
    try:
        limit = request.args.get('limit', 100, type=int)
        limit = min(limit, 1000)  # Max 1000 records
        
        predictions = db_manager.get_predictions(limit)
        return jsonify({
            'count': len(predictions),
            'predictions': predictions
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/congestion-distribution', methods=['GET'])
def get_congestion_distribution():
    """
    Get distribution of congestion levels
    """
    try:
        distribution = db_manager.get_congestion_distribution()
        return jsonify({
            'data': distribution
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/weather-impact', methods=['GET'])
def get_weather_impact():
    """
    Get traffic averages by weather condition
    """
    try:
        impact = db_manager.get_weather_impact()
        return jsonify({
            'count': len(impact),
            'data': impact
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/traffic-data', methods=['GET'])
def get_traffic_data():
    """
    Get raw traffic data
    Query params: ?limit=100&order=DESC
    """
    try:
        limit = request.args.get('limit', 100, type=int)
        order = request.args.get('order', 'DESC', type=str).upper()
        
        if order not in ['ASC', 'DESC']:
            order = 'DESC'
        
        data = db_manager.get_traffic_data(limit, order)
        return jsonify({
            'count': len(data),
            'data': data
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============================================
# HEALTH CHECK ROUTE
# ============================================

@api.route('/health', methods=['GET'])
def health_check():
    """
    Check API and database health
    """
    # Check model
    model_status = 'loaded' if model is not None else 'not loaded'
    
    # Check database
    db_status = db_manager.test_connection()
    
    # Overall health
    healthy = model is not None and db_status.get('connected', False)
    
    return jsonify({
        'status': 'healthy' if healthy else 'unhealthy',
        'model': model_status,
        'database': db_status,
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }), 200 if healthy else 503

# ============================================
# ERROR HANDLERS
# ============================================

@api.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404

@api.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500