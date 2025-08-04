# 🌤️ Dockerized Weather Forecast App

A simple, beautiful weather forecast web app built with **Flask**, integrated with **WeatherAPI**, and fully **Dockerized** for portability.

---

## 🚀 Features

- 🌍 Search weather by city name
- 🔥 Real-time data using [WeatherAPI.com](https://weatherapi.com)
- 🐳 Fully containerized with Docker
- 💅 Styled with inline CSS (no extra libraries)
- 💻 Works anywhere — just `docker run` it!

---

## 🛠️ Tech Stack

- **Backend**: Python + Flask  
- **API**: WeatherAPI (Free plan)  
- **Container**: Docker  
- **Frontend**: Pure HTML + CSS (in Flask)

---

## 📦 Run Locally with Docker

### 1. Clone this repo

```bash
git clone https://github.com/yourusername/weather-flask-docker.git
cd weather-flask-docker/app
```
### 2. Build Docker image

docker build -t weather-flask-app .
### 3. Run the container
```bash
docker run -p 5000:5000 weather-flask-app
Visit 👉 http://localhost:5000
```
## 🔑 Setup WeatherAPI Key
Sign up at  [WeatherAPI.com](https://weatherapi.com)

# Replace the api_key value in app.py with your key:

api_key = 'YOUR_API_KEY_HERE'
