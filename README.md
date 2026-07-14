# 🥗 NutriScan-AI

> An AI-powered nutrition analysis platform that helps users make healthier food choices by analyzing food images, nutrition labels, and ingredients using Artificial Intelligence.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Backend-green)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange)
![AI](https://img.shields.io/badge/AI-Powered-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

# 📖 Overview

NutriScan-AI is an intelligent nutrition assistant that empowers users to understand the nutritional value of their food instantly. By leveraging Artificial Intelligence, computer vision, and large language models, the platform analyzes food images and nutrition labels to provide calorie estimates, macronutrient breakdowns, ingredient analysis, and personalized health insights.

Whether you're tracking calories, managing a specific diet, or simply making healthier choices, NutriScan-AI makes nutrition information easy to understand and actionable. AI-assisted nutrition analysis has become an increasingly popular approach for helping users interpret food data more effectively. :contentReference[oaicite:0]{index=0}

---

# ✨ Features

## 🤖 AI-Powered Food Analysis
- Analyze food images using AI
- Automatic food recognition
- Nutrition estimation
- Ingredient analysis
- AI-generated health insights

## 📷 Image & Label Scanner
- Upload food images
- Scan nutrition labels
- OCR-based text extraction
- Ingredient identification
- Product analysis

## 🍎 Nutrition Breakdown
- Calories estimation
- Protein analysis
- Carbohydrates
- Healthy fats
- Sugar content
- Fiber information
- Vitamins & minerals

## 🩺 Personalized Health Insights
- Health score generation
- Diet recommendations
- Allergy warnings
- Harmful ingredient detection
- Personalized nutrition tips

## 📊 Dashboard & Tracking
- Nutrition history
- Daily calorie tracking
- Weekly nutrition reports
- Food analysis history
- Progress dashboard

---

# 🛠 Tech Stack

## Backend
- Python
- Flask
- SQLAlchemy
- Flask-JWT-Extended
- REST APIs

## AI
- Groq API
- Large Language Models (LLMs)
- Computer Vision
- OCR
- AI Nutrition Analysis

## Frontend
- HTML
- CSS
- JavaScript
- Bootstrap

## Database
- MySQL

---

# 📂 Project Structure

```
NutriScan-AI/
│
├── app.py
├── models/
├── routes/
├── services/
├── templates/
├── static/
├── uploads/
├── config.py
├── requirements.txt
└── README.md
```

---

# 🚀 Installation

## 1. Clone Repository

```bash
git clone https://github.com/TanmayJirekar/NutriScan1.git

cd NutriScan1
```

## 2. Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file

```env
DATABASE_URL=mysql+mysqlconnector://username:password@localhost:3306/nutriscan

SECRET_KEY=your_secret_key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=1440

GROQ_API_KEY=your_groq_api_key
```

---

## 5. Create Database

```sql
CREATE DATABASE nutriscan;
```

---

## 6. Run the Application

```bash
python app.py
```

---

# 🧠 How It Works

1. Upload a food image or nutrition label.
2. AI detects the food items or extracts label text.
3. OCR processes nutritional information.
4. AI analyzes ingredients and nutritional values.
5. A detailed nutrition report and health score are generated.
6. Personalized dietary recommendations are provided.

---

# 📸 Screenshots

Add screenshots for:

- Home Page
- Food Upload
- Nutrition Analysis
- AI Health Report
- Dashboard
- Nutrition History
- Ingredient Analysis

---

# 🚀 Future Enhancements

- 📱 Mobile Application
- 📷 Real-Time Camera Scanning
- 🌍 Multi-language Support
- 🥦 Barcode Scanner
- 🍽️ Meal Planning
- 🤖 Personalized Diet Coach
- 🩺 Integration with Wearables
- 📈 Weekly Nutrition Analytics
- ☁️ Cloud Food History
- 🏃 Fitness Tracker Integration

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository

```bash
git checkout -b feature-name
```

2. Commit your changes

```bash
git commit -m "Added new feature"
```

3. Push your branch

```bash
git push origin feature-name
```

4. Open a Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Tanmay Jirekar**

GitHub: https://github.com/TanmayJirekar

---

# 🌟 Why NutriScan-AI?

- 🤖 AI-powered nutrition analysis
- 📷 Food image recognition
- 🧾 Nutrition label OCR
- 🥗 Personalized dietary recommendations
- 📊 Intelligent health scoring
- ⚡ Fast, accurate, and user-friendly nutrition insights

---

## ⭐ Support

If you found this project useful, don't forget to leave a ⭐ on GitHub!

**Eat smarter. Live healthier. Powered by AI.**
