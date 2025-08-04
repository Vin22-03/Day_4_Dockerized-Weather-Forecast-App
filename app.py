from flask import Flask, request
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Weather Forecast 🌤️</title>
        <style>
            body {
                font-family: 'Segoe UI', sans-serif;
                background: linear-gradient(to bottom, #89f7fe, #66a6ff);
                text-align: center;
                padding-top: 80px;
                color: #333;
            }
            h2 {
                font-size: 2rem;
                margin-bottom: 30px;
            }
            input[type="text"] {
                padding: 10px;
                width: 250px;
                border: none;
                border-radius: 10px;
                font-size: 1rem;
            }
            input[type="submit"] {
                padding: 10px 20px;
                background: #4CAF50;
                color: white;
                border: none;
                border-radius: 10px;
                cursor: pointer;
                font-size: 1rem;
                margin-left: 10px;
            }
        </style>
    </head>
    <body>
        <h2>🌤️ Weather Forecast</h2>
        <form action="/weather" method="post">
            <input type="text" name="city" placeholder="Enter City Name" required />
            <input type="submit" value="Get Weather" />
        </form>
    </body>
    </html>
    '''

@app.route('/weather', methods=['POST'])
def weather():
    city = request.form['city']
    api_key = '21ed352bcc8c40539da155457250408'  # Replace with your real key
    url = f'https://api.weatherapi.com/v1/current.json?key={api_key}&q={city}'

    try:
        response = requests.get(url).json()
        print(response)  # Optional: log the full API response for debugging

        if "error" in response:
            return f"<p>City not found: {city}</p><a href='/'>Try again</a>"

        temp = response['current']['temp_c']
        desc = response['current']['condition']['text']
        icon = response['current']['condition']['icon']

        return f'''
        <html>
        <head>
            <title>Weather Result</title>
            <style>
                body {{
                    font-family: 'Segoe UI', sans-serif;
                    background: linear-gradient(to bottom, #fbc2eb, #a6c1ee);
                    text-align: center;
                    padding-top: 80px;
                    color: #222;
                }}
                img {{
                    width: 100px;
                    margin: 10px 0;
                }}
                a {{
                    display: inline-block;
                    margin-top: 20px;
                    color: #0066cc;
                    text-decoration: none;
                    font-weight: bold;
                }}
            </style>
        </head>
        <body>
            <h3>🌡️ Temperature in {city}: {temp}°C</h3>
            <p>Condition: {desc}</p>
            <img src="{icon}" alt="Weather Icon" />
            <br><br>
            <a href="/">🔄 Check Another City</a>
        </body>
        </html>
        '''
    except Exception as e:
        return f"<p>❌ Error: {e}</p><a href='/'>Try again</a>"

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")

