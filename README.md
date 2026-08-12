# 🎯 Sentiment Analyzer

An end-to-end **Sentiment Analysis web application** that takes raw text as input and predicts whether the sentiment is **Positive or Negative**.

The project goes beyond a traditional machine learning notebook by integrating the trained NLP model into a **Django-based web application** with input validation, error handling, logging, testing, security practices, and a responsive user interface.

---

## 🚀 Project Overview

Machine learning models are only one part of a real-world AI application. A model stored in a `.pkl` file is not useful to end users without a reliable system around it.

This project demonstrates the complete workflow:

**Raw Text → NLP Preprocessing → TF-IDF → ML Model → Django Backend → Prediction → User Interface**

The application is designed with a production-oriented mindset, focusing on:

* Reliable model serving
* Input validation
* Exception handling
* Server-side logging
* Automated testing
* Security best practices
* Maintainable Django architecture
* Responsive frontend experience

---

## 🧠 Machine Learning Pipeline

The sentiment classifier was trained using the **Sentiment140 dataset**, containing approximately **1.6 million tweets**.

### Preprocessing

The text preprocessing pipeline includes:

* Text normalization
* Stopword removal
* Porter stemming
* TF-IDF vectorization

### Model

A **Logistic Regression** classifier is used for sentiment classification.

The trained pipeline is persisted and integrated directly into the Django application for inference.

### Workflow

```text
Raw Tweet
    ↓
Text Cleaning
    ↓
Stopword Removal
    ↓
Porter Stemming
    ↓
TF-IDF Vectorization
    ↓
Logistic Regression
    ↓
Sentiment Prediction
```

---

## ⚙️ Backend

The backend is built using **Django**.

### Key Features

* Django Forms for structured input validation
* ML model integration with Django
* Model caching using `lru_cache`
* Layered exception handling
* Server-side logging
* CSRF protection
* Environment-based configuration
* Proper static file handling

### Model Caching

The trained model is loaded once and cached in memory instead of being reloaded for every prediction request.

This reduces unnecessary disk I/O and avoids repeatedly initializing the ML pipeline.

Conceptually:

```text
First Request
     ↓
Load Model
     ↓
Cache Model
     ↓
Prediction
     
Next Requests
     ↓
Use Cached Model
     ↓
Prediction
```

---

## 🎨 Frontend

The application provides a clean and responsive interface built using:

* HTML
* CSS
* Bootstrap 5
* Django Templates

The interface includes:

* Text input area
* Input validation
* Prediction result
* Loading state
* User-friendly error messages
* Responsive layout

The goal is to keep the prediction workflow simple and understandable for non-technical users.

---

## ✅ Testing

The project includes Django test cases covering both normal and edge-case scenarios.

Tests include:

* Valid text prediction
* Empty input
* Oversized input
* Special characters
* Prediction workflow

The focus is not only on whether the model produces a prediction, but also on how the application behaves when users provide invalid or unexpected input.

Run the test suite with:

```bash
python manage.py test predictor
```

---

## 🔒 Security & Production Practices

Several Django and application-level practices have been incorporated to make the application safer and easier to deploy.

### Security

* CSRF protection
* No hardcoded secrets
* Environment-variable-based configuration
* Production `DEBUG=False` configuration
* Input validation

### Error Handling

Application exceptions are handled on the server side and logged appropriately rather than exposing raw error details to users.

---

## 🛠️ Tech Stack

| Category           | Technology             |
| ------------------ | ---------------------- |
| Language           | Python                 |
| Machine Learning   | Scikit-learn           |
| NLP                | NLTK                   |
| ML Algorithm       | Logistic Regression    |
| Feature Extraction | TF-IDF                 |
| Web Framework      | Django                 |
| Frontend           | HTML, CSS, Bootstrap 5 |
| Dataset            | Sentiment140           |
| Testing            | Django Test Framework  |
| Version Control    | Git & GitHub           |

---

## 📁 Project Structure

```text
SentimentAnalysis/
│
├── predictor/
│   ├── migrations/
│   ├── templates/
│   ├── tests.py
│   ├── forms.py
│   ├── views.py
│   └── ...
│
├── sentiment_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── ...
│
├── static/
│   └── ...
│
├── templates/
│   └── ...
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

> The exact structure may vary depending on your local project configuration.

---

## 💻 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Sentiment_analyzer.git
cd Sentiment_analyzer
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Run the development server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

---

## 🧪 Running Tests

Run all tests:

```bash
python manage.py test
```

Or run tests specifically for the predictor application:

```bash
python manage.py test predictor
```

---

## 🔮 Future Improvements

Possible future improvements include:

* Docker containerization
* REST API endpoint for predictions
* Deployment using AWS or another cloud platform
* CI/CD pipeline
* Model monitoring
* Prediction analytics dashboard
* Authentication and user management
* Support for additional sentiment classes
* Experiment tracking and model versioning
* Automated model retraining pipeline

---

## 📊 Use Cases

The system can be adapted for applications such as:

* Customer feedback analysis
* Product review analysis
* Social media monitoring
* Brand sentiment tracking
* Survey response analysis
* Customer support feedback

---

## 🎯 Key Learning

This project reinforced an important lesson:

> **Building the ML model is only one part of building an ML product.**

The real engineering challenge lies in creating a system around the model that can:

* Validate user input
* Serve predictions efficiently
* Handle failures gracefully
* Protect sensitive configuration
* Be tested reliably
* Remain maintainable as the application grows

This project was built to bridge the gap between **machine learning experimentation and real-world application development**.

---

## 👨‍💻 Author

**Rishabh Mishra**

Interested in **Machine Learning, NLP, AI Engineering, Backend Development, and building production-oriented AI applications.**

---

## ⭐ Feedback

If you find this project useful, consider giving the repository a ⭐.

Feel free to open an issue or share feedback and suggestions for improving the project.
