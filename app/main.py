import os
from flask import Flask, jsonify, render_template
from app.cache import get_cache, set_cache, r
import time
template_dir = os.path.join(os.path.dirname(__file__), 'templates')
app = Flask(__name__, template_folder=template_dir) 

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/data')
def get_data():
    cached = get_cache("my_data")
    if cached:
        return jsonify({"source": "redis", "data": "Here is your cache data"})
    
    # simulate slow fetch
    time.sleep(3)
    data = "Here is your fresh data!"
    
    set_cache("my_data", data)
    return jsonify({"source": "origin", "data": data})

@app.route('/clear-cache', methods=['POST'])
def clear_cache():
    try:
        
        r.delete("my_data")
        return jsonify({"status": "success", "message": "Cache cleared!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    print("🚀 Starting Flask App")
    app.run(host="0.0.0.0", port=5000)
