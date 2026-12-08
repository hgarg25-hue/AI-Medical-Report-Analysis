# 🩺 AI Medical Report Analysis System


## ⚠️ Disclaimer

This project is developed for educational and research purposes only. The generated findings, alerts, and suggestions are preliminary and should not be considered a substitute for professional medical diagnosis or clinical judgment.

### AI-Powered Healthcare Application Using Python, Machine Learning & OCR

## 📌 Project Overview

The **AI Medical Report Analysis System** is an AI-based healthcare application developed using Python and Streamlit. It uses Optical Character Recognition (OCR), Machine Learning, and Image Processing techniques to automate the extraction and preliminary analysis of medical reports.

The system supports three types of medical documents: Blood Reports, X-Ray Reports, and Medical Prescriptions. It extracts relevant information, identifies abnormal medical values, generates preliminary diagnosis suggestions, and creates automated report summaries.

The main objective of this project is to explore how Artificial Intelligence and Machine Learning can simplify medical document processing and support healthcare professionals in preliminary report analysis.

## ✨ Features

- 📄 **Medical Report Upload:** Upload medical reports in PDF and image formats.
- 📷 **Camera Input:** Capture medical reports directly using a camera.
- 🔍 **OCR Text Extraction:** Extract text from scanned documents using Tesseract OCR.
- 🧪 **Blood Report Analysis:** Extract Hemoglobin, WBC, Platelets, RBC, and Glucose values.
- 🩻 **X-Ray Report Analysis:** Identify basic findings from X-ray report text.
- 💊 **Prescription Analysis:** Analyze prescription text and generate basic suggestions.
- 🚨 **Abnormality Detection:** Identify medical values outside predefined reference ranges.
- 💡 **Diagnosis Suggestions:** Generate preliminary suggestions based on extracted medical parameters.
- 📝 **Automated Summary:** Generate structured summaries of medical reports.
- 🔐 **User Authentication:** Separate Admin and Doctor login access.
- 📊 **Admin Dashboard:** Evaluate the machine learning model and view performance metrics.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Scikit-learn | Machine Learning |
| Random Forest | Disease classification model |
| Pandas | Data processing |
| NumPy | Numerical operations |
| OpenCV | Image preprocessing |
| Tesseract OCR | Text extraction |
| Pytesseract | Python OCR integration |
| Pillow | Image handling |
| PDF2Image | PDF-to-image conversion |
| Joblib | Model saving and loading |

## 🧠 Machine Learning Approach

The project uses a **Random Forest Classifier** for preliminary classification of sample medical data.

The model uses the following parameters:

- Hemoglobin
- WBC
- Glucose

The model is trained using sample data and saved using Joblib for later evaluation and prediction.

## ⚙️ Working Process

1. User logs into the application as Admin or Doctor.
2. Doctor selects an input method.
3. Medical report is uploaded or captured using a camera.
4. OCR extracts text from the medical document.
5. The system detects the report category.
6. Relevant medical information is extracted.
7. Abnormal values and basic findings are identified.
8. Preliminary suggestions are generated.
9. An automated medical report summary is displayed.

## 📂 Project Structure

```text
AI-Medical-Report-Analysis/
│
├── app.py
│
├── src/
│   ├── auth/
│   │   └── auth.py
│   │
│   ├── ocr/
│   │   └── extraction.py
│   │
│   ├── preprocessing/
│   │   └── medical_parser.py
│   │
│   ├── reports/
│   │   ├── detector.py
│   │   ├── blood_analysis.py
│   │   ├── xray_analysis.py
│   │   └── prescription_analysis.py
│   │
│   ├── diagnosis/
│   │   ├── abnormal_detector.py
│   │   └── suggestions.py
│   │
│   ├── ml/
│   │   ├── train_model.py
│   │   └── model_evaluation.py
│   │
│   ├── summary/
│   │   └── report_summary.py
│   │
│   └── ui/
│       └── admin.py
│
├── models/
│   └── disease_model.pkl
│
├── requirements.txt
├── .gitignore
└── README.md
```


## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Medical-Report-Analysis.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Medical-Report-Analysis
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 5. Install External Dependencies

Install the following system software:

- Tesseract OCR
- Poppler (required for PDF processing)


### 6. Train the Machine Learning Model

```bash
python -m src.ml.train_model
```

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## 📸 Application Screenshots

- Login Page
  <img width="1920" height="1080" alt="Screenshot 2026-01-11 225744" src="https://github.com/user-attachments/assets/8aa00620-2aab-4019-9a97-49638d01da2d" />

- Doctor Interface
  <img width="1920" height="1080" alt="Screenshot 2026-01-11 230107" src="https://github.com/user-attachments/assets/9e23c206-14e3-4027-a690-a63c846e4ce5" />

- Medical Report Upload
  <img width="1920" height="1080" alt="Screenshot 2026-01-11 230528" src="https://github.com/user-attachments/assets/da99661c-8cce-4440-a6d0-71069b5cdf04" />

- Blood Report Analysis
  <img width="1920" height="1080" alt="Screenshot 2026-01-11 231351" src="https://github.com/user-attachments/assets/a3bcbf26-42da-4507-a74d-32699ac96057" />

- Patient Priority Queue
  <img width="905" height="266" alt="Screenshot 2026-05-27 132917" src="https://github.com/user-attachments/assets/4b03ac09-bc87-4a53-8807-33968f227983" />

- Diagnosis Suggestions and Alerts
  <img width="723" height="833" alt="Screenshot 2026-05-27 133905" src="https://github.com/user-attachments/assets/e582575a-9626-4ae5-b07b-f1b0dc9e4347" />


## 🔮 Future Enhancements

- Advanced Machine Learning and Deep Learning models.
- Improved medical image analysis.
- Patient history and report management.
- Automated PDF report generation.
- Patient risk scoring.
- Database integration for medical records.
- Improved authentication and security.
- Enhanced NLP-based medical text analysis.

## 🎯 Project Objective

To develop an AI-based system that explores the use of OCR, Machine Learning, and image processing for automating medical report extraction and preliminary analysis.


## 👩‍💻 Author

**Himanshi Garg**

BCA (Artificial Intelligence and Machine Learning)

Interested in Python, Artificial Intelligence, Machine Learning, and Software Development.

---

⭐ If you find this project interesting, consider giving this repository a star!
