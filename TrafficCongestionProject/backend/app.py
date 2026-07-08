# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import joblib
# import json
# from utils import prepare_features, get_congestion_level
# from config import MODEL_PATH, METADATA_PATH

# app = Flask(__name__)
# CORS(app)

# print("Loading model...")
# model = joblib.load(MODEL_PATH)
# with open(METADATA_PATH, 'r') as f:
#     metadata = json.load(f)
# print(f"✅ Model loaded: {metadata['best_model']}")

# model = None
# metadata = {
#     "best_model": "Not trained yet",
#     "r2_score": 0,
#     "features": []
# }

# @app.route('/')
# def home():
#     return jsonify({
#         'message': 'Traffic Prediction API',
#         'status': 'Running',
#         'model': metadata['best_model'],
#         'r2_score': metadata['r2_score']
#     })

# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         data = request.json
        
#         features = prepare_features(data, metadata['features'])
#         prediction = model.predict(features)[0]
#         prediction = int(prediction)
        
#         congestion = get_congestion_level(prediction)
        
#         return jsonify({
#             'predicted_traffic': prediction,
#             'congestion_level': congestion,
#             'model': metadata['best_model'],
#             'date_time': data['date_time']
#         })
#     except Exception as e:
#         return jsonify({'error': str(e)}), 400

# @app.route('/model-info', methods=['GET'])
# def model_info():
#     return jsonify(metadata)

# if __name__ == '__main__':
#     print("\n" + "="*60)
#     print("🚀 TRAFFIC PREDICTION API")
#     print("="*60)
#     print(f"✅ Model: {metadata.get('best_model', 'N/A')}")
#     print(f"✅ R² Score: {metadata.get('r2_score', 0):.4f}")
#     print(f"✅ MAE: {metadata.get('mae', 0):.2f}")
#     print(f"✅ Server: http://localhost:5000")
#     print("="*60 + "\n")
#     app.run(debug=True, port=5000)
# ===============================


# from flask import Flask, request, jsonify
# from flask_cors import CORS
# import joblib
# import json
# from utils import prepare_features, get_congestion_level
# from config import MODEL_PATH, METADATA_PATH

# app = Flask(__name__)
# CORS(app)

# print("Loading model...")
# model = joblib.load(MODEL_PATH)

# with open(METADATA_PATH, 'r') as f:
#     metadata = json.load(f)

# print(f"✅ Model loaded: {metadata['best_model']}")

# @app.route('/')
# def home():
#     return jsonify({
#         'message': 'Traffic Prediction API',
#         'status': 'Running',
#         'model': metadata['best_model'],
#         'r2_score': metadata['r2_score']
#     })

# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         data = request.json

#         features = prepare_features(data, metadata['features'])
#         prediction = int(model.predict(features)[0])

#         congestion = get_congestion_level(prediction)

#         return jsonify({
#             'predicted_traffic': prediction,
#             'congestion_level': congestion,
#             'model': metadata['best_model'],
#             'date_time': data['date_time']
#         })
#     except Exception as e:
#         return jsonify({'error': str(e)}), 400

# @app.route('/model-info', methods=['GET'])
# def model_info():
#     return jsonify(metadata)

# if __name__ == '__main__':
#     print("\n" + "="*60)
#     print("🚀 TRAFFIC PREDICTION API")
#     print("="*60)
#     print(f"✅ Model: {metadata.get('best_model', 'N/A')}")
#     print(f"✅ R² Score: {metadata.get('r2_score', 0):.4f}")
#     print(f"✅ MAE: {metadata.get('mae', 0):.2f}")
#     print(f"✅ Server: http://localhost:5000")
#     print("="*60 + "\n")
#     app.run(debug=True, port=5000)


# ===================

# from flask import Flask, request, jsonify, render_template
# from flask_cors import CORS
# import joblib
# import json
# from utils import prepare_features, get_congestion_level
# from config import MODEL_PATH, METADATA_PATH

# app = Flask(__name__)
# CORS(app)
# # app = Flask(__name__, template_folder="../templates")
# # CORS(app)
# # Load model and metadata
# print("Loading model...")
# model = joblib.load(MODEL_PATH)

# with open(METADATA_PATH, "r") as f:
#     metadata = json.load(f)

# print(f"Model loaded: {metadata['best_model']}")

# # -------------------- ROUTES --------------------

# # Home → HTML page
# @app.route('/')
# def home():
#     return render_template('index.html')

# # API status
# @app.route('/api/status')
# def api_status():
#     return jsonify({
#         "message": "Traffic Prediction API",
#         "status": "Running",
#         "model": metadata["best_model"],
#         "r2_score": metadata["r2_score"]
#     })

# # Prediction API
# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         data = request.json

#         features = prepare_features(data, metadata['features'])
#         prediction = int(model.predict(features)[0])
#         congestion = get_congestion_level(prediction)

#         return jsonify({
#             "predicted_traffic": prediction,
#             "congestion_level": congestion,
#             "model": metadata["best_model"]
#         })

#     except Exception as e:
#         return jsonify({"error": str(e)}), 400

# # Model info
# @app.route('/model-info')
# def model_info():
#     return jsonify(metadata)

# # -------------------- RUN --------------------
# if __name__ == '__main__':
#     print("\nTRAFFIC PREDICTION API")
#     print(f"Model: {metadata['best_model']}")
#     print(f" R² Score: {metadata['r2_score']}")
#     print(" Server running at http://127.0.0.1:5000\n")
#     app.run(debug=True, port=5000)
# ========================================================
# from flask import Flask, request, jsonify, render_template
# from flask_cors import CORS
# import joblib
# import json
# import os
# from utils import prepare_features, get_congestion_level
# from config import MODEL_PATH, METADATA_PATH

# # ============================================
# # FLASK APP SETUP
# # ============================================
# app = Flask(__name__, 
#             template_folder='../templates',
#             static_folder='../static',
#             static_url_path='/static')
# CORS(app)

# # ============================================
# # LOAD MODEL
# # ============================================
# try:
#     model = joblib.load(MODEL_PATH)
#     with open(METADATA_PATH, "r") as f:
#         metadata = json.load(f)
#     print(f"✅ Model loaded: {metadata['best_model']}")
# except Exception as e:
#     print(f"⚠️ Model not found: {e}")
#     model = None
#     metadata = {
#         "best_model": "Not trained",
#         "r2_score": 0,
#         "features": []
#     }

# # ============================================
# # ROUTES
# # ============================================

# @app.route("/")
# def home():
#     """Serve the main HTML page"""
#     return render_template("index.html")

# @app.route("/predict", methods=["POST"])
# def predict():
#     """Handle traffic prediction"""
#     try:
#         if model is None:
#             return jsonify({"error": "Model not trained yet"}), 400

#         data = request.json
#         print("📥 Received:", data)

#         # Prepare features
#         features = prepare_features(data, metadata["features"])
        
#         # Make prediction
#         prediction = int(model.predict(features)[0])
#         congestion = get_congestion_level(prediction)

#         result = {
#             "predicted_traffic": prediction,
#             "congestion_level": congestion,
#             "model": metadata["best_model"],
#             "date_time": data["date_time"]
#         }
        
#         print("📤 Returning:", result)
#         return jsonify(result)

#     except Exception as e:
#         print("❌ Error:", e)
#         import traceback
#         traceback.print_exc()
#         return jsonify({"error": str(e)}), 400

# @app.route("/model-info")
# def model_info():
#     """Get model information"""
#     return jsonify(metadata)

# @app.route("/api/status")
# def api_status():
#     """API health check"""
#     return jsonify({
#         "status": "Running",
#         "model": metadata.get("best_model", "N/A"),
#         "r2_score": metadata.get("r2_score", 0)
#     })

# # ============================================
# # RUN SERVER
# # ============================================
# if __name__ == "__main__":
#     print("\n" + "="*60)
#     print("TRAFFIC PREDICTION API")
#     print("="*60)
#     print(f"Model: {metadata.get('best_model', 'N/A')}")
#     print(f"R² Score: {metadata.get('r2_score', 0):.4f}")
#     print(f"Server: http://127.0.0.1:5000")
#     print(f"Frontend: http://127.0.0.1:5000")
#     print("="*60 + "\n")
    
#     app.run(debug=True, port=5000, host='127.0.0.1')


# from flask import Flask, request, jsonify, render_template
# from flask_cors import CORS
# import joblib
# import json
# import os
# from utils import prepare_features, get_congestion_level
# from config import MODEL_PATH, METADATA_PATH

# # ============================================
# # GET ABSOLUTE PATHS
# # ============================================
# # BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# # TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')
# # STATIC_DIR = os.path.join(BASE_DIR, 'static')

# # print(f"📁 Base Directory: {BASE_DIR}")
# # print(f"📁 Template Directory: {TEMPLATE_DIR}")
# # print(f"📁 Static Directory: {STATIC_DIR}")

# # # Check if folders exist
# # if not os.path.exists(TEMPLATE_DIR):
# #     print(f"❌ ERROR: templates folder not found at {TEMPLATE_DIR}")
# #     print("Creating templates folder...")
# #     os.makedirs(TEMPLATE_DIR, exist_ok=True)

# # if not os.path.exists(STATIC_DIR):
# #     print(f"❌ ERROR: static folder not found at {STATIC_DIR}")
# #     print("Creating static folder...")
# #     os.makedirs(STATIC_DIR, exist_ok=True)

# # # Check if index.html exists
# # index_path = os.path.join(TEMPLATE_DIR, 'index.html')
# # if os.path.exists(index_path):
# #     print(f"✅ Found index.html at: {index_path}")
# # else:
# #     print(f"❌ ERROR: index.html not found at: {index_path}")
# #     print("\nPlease ensure index.html is in the templates folder!")

# # ============================================
# # FLASK APP SETUP
# # ============================================
# # app = Flask(__name__, 
# #             template_folder=TEMPLATE_DIR,
# #             static_folder=STATIC_DIR,
# #             static_url_path='/static')
# # CORS(app)
# app = Flask(__name__)
# CORS(app)


# # ============================================
# # LOAD MODEL
# # ============================================
# try:
#     model = joblib.load(MODEL_PATH)
#     with open(METADATA_PATH, "r") as f:
#         metadata = json.load(f)
#     print(f"Model loaded: {metadata['best_model']}")
# except Exception as e:
#     print(f"Model not found: {e}")
#     model = None
#     metadata = {
#         "best_model": "Not trained",
#         "r2_score": 0,
#         "features": []
#     }

# # ============================================
# # ROUTES
# # ============================================

# @app.route("/")
# def home():
#     return render_template("index.html")

# @app.route("/predict", methods=["POST"])
# def predict():
#     """Handle traffic prediction"""
#     try:
#         if model is None:
#             return jsonify({"error": "Model not trained yet"}), 400

#         data = request.json
#         print("📥 Received:", data)

#         features = prepare_features(data, metadata["features"])
#         prediction = int(model.predict(features)[0])
#         congestion = get_congestion_level(prediction)

#         result = {
#             "predicted_traffic": prediction,
#             "congestion_level": congestion,
#             "model": metadata["best_model"],
#             "date_time": data["date_time"]
#         }
        
#         print("📤 Returning:", result)
#         return jsonify(result)

#     except Exception as e:
#         print("❌ Error:", e)
#         import traceback
#         traceback.print_exc()
#         return jsonify({"error": str(e)}), 400

# @app.route("/model-info")
# def model_info():
#     """Get model information"""
#     return jsonify(metadata)

# @app.route("/api/status")
# def api_status():
#     return jsonify({
#         "status": "Running",
#         "model": metadata.get("best_model", "N/A"),
#         "r2_score": metadata.get("r2_score", 0)
#     })

# # ============================================
# # RUN SERVER
# # ============================================
# if __name__ == "__main__":
#     print("\n" + "="*60)
#     print("🚀 TRAFFIC PREDICTION API")
#     print("="*60)
#     print(f"✅ Model: {metadata.get('best_model', 'N/A')}")
#     print(f"✅ R² Score: {metadata.get('r2_score', 0):.4f}")
#     print(f"✅ Server: http://127.0.0.1:5000")
#     if __name__ == "__main__":
#      print("\n" + "="*60)


from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib
import json
from utils import prepare_features, get_congestion_level
from config import MODEL_PATH, METADATA_PATH

app = Flask(__name__)
CORS(app)

# ===============================
# LOAD MODEL
# ===============================
print("Loading model...")

try:
    model = joblib.load(MODEL_PATH)
    with open(METADATA_PATH, "r") as f:
        metadata = json.load(f)
    print("Model loaded:", metadata["best_model"])

except Exception as e:
    print("Model not found:", e)
    model = None
    metadata = {
        "best_model": "Not trained",
        "r2_score": 0,
        "features": []
    }

# ===============================
# ROUTES
# ===============================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        if model is None:
            return jsonify({"error": "Model not trained yet"}), 400

        data = request.json

        # 🔥 SAFETY: if metadata features missing, hardcode
        feature_list = metadata.get("features")
        if not feature_list:
            feature_list = [
                "hour", "day_of_week", "month", "is_weekend", "is_rush_hour",
                "hour_sin", "hour_cos", "day_sin", "day_cos", "month_sin", "month_cos",
                "traffic_lag_1h", "traffic_lag_2h", "traffic_lag_3h", "traffic_lag_24h",
                "traffic_rolling_mean_3h", "traffic_rolling_mean_6h",
                "traffic_rolling_std_3h",
                "temp_celsius", "weather_main_encoded", "bad_weather", "clouds_all"
            ]

        features = prepare_features(data, feature_list)

        raw_pred = model.predict(features)[0]
        prediction = max(0, int(raw_pred))   # clamp negative

        congestion = get_congestion_level(prediction)

        return jsonify({
            "predicted_traffic": prediction,
            "congestion_level": congestion,
            "model": metadata.get("best_model", "N/A")
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route("/api/status")
def api_status():
    return jsonify({
        "status": "Running",
        "model": metadata.get("best_model", "N/A"),
        "r2_score": metadata.get("r2_score", 0)
    })


# ===============================
# RUN SERVER
# ===============================
if __name__ == "__main__":
    print("=" * 60)
    print("TRAFFIC PREDICTION API")
    print("Model:", metadata.get("best_model", "N/A"))
    print("R2 Score:", metadata.get("r2_score", 0))
    print("Server: http://127.0.0.1:5000")
    print("=" * 60)

    app.run(debug=True, port=5000)
