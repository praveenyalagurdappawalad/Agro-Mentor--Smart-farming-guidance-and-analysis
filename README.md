# Agro_Mentor
🌱 Agro Mentor – AI-Powered Crop Recommendation System

🌱 Agro Mentor is an AI-powered sustainable agriculture platform that helps farmers make smarter, data-driven decisions.
It combines machine learning, real-time weather insights, market price trends, sustainable farming tips, and an interactive AI assistant to act as a digital mentor for farmers, improving both yield and profitability. 🌾🌍

Features

🔮 Crop Recommendation – Suggests the most suitable crops based on soil nutrients (N, P, K), temperature, humidity, pH, and rainfall.

🌡️ Real-Time Weather Updates – Integrated with OpenWeatherMap API to fetch weather conditions.

💰 Market Price Finder – Shows approximate market prices of crops across major Indian cities.

🌿 Agricultural Tips – Provides best practices for sustainable farming.

🤖 AI Agriculture Assistant – Agriculture-focused chatbot powered by LangChain + Ollama.

💬 Discussion Forum – Farmers can post, share queries, and get automated responses for common questions.

📧 Contact Page – Developer details and social links.

🎨 Modern UI & Themes – Beautiful animated interface with multiple themes (Green Forest, Ocean Blue, Sunset Orange, Purple Dream).

🛠️ Tech Stack

Frontend/UI: Streamlit

ML Model: Scikit-learn (Pickle-based crop recommendation model)

Backend APIs: OpenWeatherMap API (Weather)

AI Assistant: LangChain + Ollama (deepseek-r1:8b)

Database: CSV-based storage for discussions

Libraries: Pandas, NumPy, Requests, PIL

📂 Project Structure
📁 Agro-Mentor
 ┣ 📜 app.py               # Main Streamlit app
 ┣ 📜 model.pkl            # ML model for crop recommendation
 ┣ 📜 discussion.csv       # Stores discussion posts
 ┣ 📜 requirements.txt     # Dependencies
 ┗ 📜 README.md            # Project documentation

🌍 Impact

Agro Mentor helps farmers:
✅ Choose the right crops for their land
✅ Stay updated with real-time weather
✅ Track crop prices across cities
✅ Learn sustainable agricultural practices
✅ Connect with other farmers for discussion

How to Run

Clone the repo:

git clone https://github.com/your-username/agro-mentor.git
cd agro-mentor


Install dependencies:

pip install -r requirements.txt


Run the Streamlit app:

streamlit run app.py


✉️ Developed by: Lohit Narayan Badiger
 
