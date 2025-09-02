from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None

    print("🔥 Route function is being called")  # ← This should always print

    if request.method == 'POST':
        print("✅ FORM SUBMITTED")

        pincode = request.form['pincode']
        print("📦 Pincode received:", pincode)

        url = f"https://india-pincode-with-latitude-and-longitude.p.rapidapi.com/api/v1/pincode/{pincode}"

        headers = {
            "X-RapidAPI-Key": "0c6ee3b86amsh2fa3e75d9a3ba39p1bbaecjsn2b00a888fa34",
            "X-RapidAPI-Host": "india-pincode-with-latitude-and-longitude.p.rapidapi.com"
        }

        try:
            response = requests.get(url, headers=headers, timeout=5)
            print("✅ STATUS CODE:", response.status_code)
            print("📨 RESPONSE TEXT:", response.text)

            if response.status_code == 200:
                data = response.json()
                if data and isinstance(data, list) and len(data) > 0:
                    info = data[0]
                    result = {
                        "pincode": info.get("pincode"),
                        "area": info.get("area"),
                        "district": info.get("district"),
                        "state": info.get("state"),
                        "latitude": info.get("lat"),
                        "longitude": info.get("lng")
                    }
                else:
                    error = "Invalid pincode or no data found"
            else:
                error = f"API Error: {response.status_code}"
        except Exception as e:
            error = f"Exception: {e}"

    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)
