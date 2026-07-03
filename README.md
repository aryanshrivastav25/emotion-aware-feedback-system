# Emotion-Aware Feedback System

## Overview

The Emotion-Aware Feedback System is a Django-based web application that analyzes student feedback and predicts the underlying emotional sentiment using Machine Learning techniques. The system enables educational institutions and faculty members to gain deeper insights into student experiences by going beyond traditional feedback collection methods.

The application processes textual feedback, extracts meaningful features, performs sentiment analysis, and classifies emotions to help identify patterns in student responses.

---

## Features

* User Authentication and Authorization
* Student Feedback Submission
* Faculty-wise Feedback Management
* Emotion Prediction using Machine Learning
* Sentiment Analysis using VADER and TextBlob
* Student Dashboard
* Faculty Dashboard
* Feedback History Tracking
* Secure Data Storage and Management

---

## Technology Stack

### Backend

* Django
* Python

### Machine Learning

* Scikit-Learn
* NumPy
* Pandas
* SciPy
* VADER Sentiment Analysis
* TextBlob

### Database

* SQLite

### Frontend

* HTML
* CSS

---

## Project Structure

```text
emotion_project/
│
├── accounts/
├── feedback/
├── emotion_model/
├── emotion_project/
├── templates/
├── assets/
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Screenshots

### Faculty Dashboard

![Faculty Dashboard](assets/faculty_dashboard.png)

### Student Dashboard

![Student Dashboard](assets/student_dashboard.png)

### Student Feedback List

![Student Feedback List](assets/student_feedback_list.png)

---

## Machine Learning Pipeline

The system uses a trained machine learning pipeline for emotion prediction. The workflow includes:

1. Text preprocessing and cleaning
2. Feature extraction using vectorization techniques
3. Sentiment score generation using VADER
4. Additional sentiment analysis using TextBlob
5. Feature scaling and selection
6. Emotion classification using a trained Support Vector Classifier (SVC)

The trained model and preprocessing components are stored as serialized `.pkl` files and loaded during prediction.

---

## Installation and Setup

### Clone the Repository

```bash
git clone https://github.com/AyushBasera/emotion-aware-feedback-system.git
cd emotion-aware-feedback-system
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
DEBUG=True
```

### Apply Migrations

```bash
python manage.py migrate
```

### Run Development Server

```bash
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

---

