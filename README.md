# AZ4C.AI – Customer Review Classification & Weekly Complaint Reporting

**Campus Level 2 Project | Artificial Intelligence & Machine Learning**

## 1. Project Overview

AZ4C.AI is a customer feedback analysis project designed to automatically classify customer reviews based on their themes and sentiments.

Businesses receive large volumes of customer feedback through reviews, applications, websites, and other platforms. Manually analyzing these reviews is time-consuming and makes it difficult to identify recurring customer complaints.

This project aims to solve this problem using Natural Language Processing (NLP) and Machine Learning techniques.

The system analyzes customer reviews and performs two major classification tasks:

1. **Theme Classification:** Identifies what the customer is talking about.
2. **Sentiment Classification:** Identifies whether the customer's feedback is positive, negative, or neutral.

The ultimate goal is to generate weekly complaint reports that help businesses understand recurring problems and make data-driven decisions.

## 2. Problem Statement

Businesses receive thousands of customer reviews, making manual feedback analysis inefficient and difficult to scale.

Without automated analysis, businesses may struggle to:

- Identify frequently occurring customer complaints.
- Understand customer satisfaction levels.
- Categorize large volumes of unstructured feedback.
- Track complaint patterns over time.
- Identify areas that require operational improvement.

**Proposed Solution:**

Develop a machine learning-based system that automatically processes customer reviews, classifies them into predefined themes and sentiment categories, and supports the generation of weekly complaint reports.

## 3. Project Objectives

- Automate customer review analysis using NLP and Machine Learning.
- Classify customer feedback into predefined complaint categories.
- Identify positive, negative, and neutral customer sentiments.
- Experiment with different machine learning classification algorithms.
- Evaluate model performance using standard evaluation metrics.
- Identify common customer complaints and patterns.
- Generate meaningful weekly complaint summaries.

## 4. Classification Categories

### A. Theme Classification

The project uses seven predefined theme categories:

| Category | Description |
|---|---|
| `late_delivery` | Complaints related to delayed deliveries. |
| `cold_food` | Complaints about food arriving cold. |
| `wrong_item` | Incorrect or missing items in an order. |
| `rude_staff` | Complaints about rude or unprofessional staff. |
| `price` | Feedback related to product prices or charges. |
| `app_issue` | Technical problems related to the application. |
| `other` | Reviews that do not belong to the predefined categories. |

### B. Sentiment Classification

The project uses three sentiment categories:

| Category | Description |
|---|---|
| `positive` | Customer expresses satisfaction or happiness. |
| `negative` | Customer expresses dissatisfaction or complaints. |
| `neutral` | Customer expresses information without a clear positive or negative sentiment. |

**Example:**

Input Review:

"My pizza arrived cold and the delivery was very late."

Expected classification:

- Theme: `cold_food` (example primary theme)
- Sentiment: `negative`

## 5. Project Workflow

The project follows a machine learning pipeline:

1. **Dataset Collection:** Load customer reviews from the dataset.
2. **Data Inspection:** Understand the dataset structure and identify labelled and unlabelled records.
3. **Data Preprocessing:** Prepare the review text for analysis.
4. **Exploratory Data Analysis (EDA):** Examine data distribution, missing values, and review patterns.
5. **Feature Extraction:** Apply TF-IDF to convert text into numerical features.
6. **Model Training:** Experiment with Naive Bayes and Logistic Regression.
7. **Model Evaluation:** Evaluate classification performance using appropriate metrics.
8. **Review Classification:** Predict themes and sentiments for customer reviews.
9. **Weekly Reporting:** Summarize complaint categories and sentiment trends.

## 6. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and feature extraction |
| TF-IDF | Text feature extraction |
| Naive Bayes | Classification algorithm |
| Logistic Regression | Classification algorithm |
| Jupyter Notebook | Data exploration and experimentation |
| Matplotlib | Data visualization |
| Pytest | Automated testing |

*The dependency list should match the actual packages in requirements.txt.*

## 7. Machine Learning Algorithms

### 7.1 TF-IDF (Term Frequency–Inverse Document Frequency)

TF-IDF is a text feature extraction technique used to convert customer reviews into numerical representations.

It measures the importance of words based on their frequency in a document and their distribution across the document collection.

This allows machine learning algorithms to process and learn from textual customer feedback.

### 7.2 Naive Bayes

Naive Bayes is a probabilistic supervised machine learning algorithm based on Bayes' theorem.

It calculates the probability of an input belonging to different classes and predicts the most likely category.

It is commonly used for text classification because it is computationally efficient.

### 7.3 Logistic Regression

Logistic Regression is a supervised machine learning algorithm used for classification.

It estimates the probability of an input belonging to a particular class and predicts the appropriate category.

It is commonly used with TF-IDF features for text classification.

### 7.4 Model Evaluation

The classification models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

These metrics help evaluate the performance of the models and identify classification errors.

## 8. Dataset Description

The project uses `reviews.csv` as its primary dataset.

The dataset contains customer review information and available classification labels.

The data is separated into labelled and unlabelled records for the relevant analysis and experimentation.

- **Labelled Data:** Reviews with known theme and/or sentiment labels, used for supervised model training and evaluation.
- **Unlabelled Data:** Reviews without the required labels, which can be used for prediction after model training.

## 9. Project Structure

```text
AZ4C.AI/
│
├── reviews.csv
│
├── eda.ipynb
│
├── classifier.py
│
├── llm.py
│
├── __init__.py
│
├── requirements.txt
│
├── conftest.py
│
├── test_sample.py
│
├── README.md
│
└── RESEARCH.md
```

### File Descriptions

| File | Description |
|---|---|
| `reviews.csv` | Customer review dataset. |
| `eda.ipynb` | Exploratory Data Analysis and visualizations. |
| `classifier.py` | Main classification-related logic. |
| `llm.py` | LLM-related functionality. |
| `__init__.py` | Python package initialization. |
| `requirements.txt` | Required Python dependencies. |
| `conftest.py` | Shared pytest configuration and fixtures. |
| `test_sample.py` | Automated project tests. |
| `README.md` | Project documentation. |
| `RESEARCH.md` | Research notes and experimental findings. |

## 10. Experimental Results

During the theme classification experiments, Logistic Regression achieved a reported accuracy of **91.67%**.

Naive Bayes and Logistic Regression were explored to compare their performance on the customer review classification task.

Model evaluation also involves examining classification errors and understanding how different categories are predicted.

**Note:** The reported 91.67% result refers to the earlier theme classification evaluation. Sentiment evaluation requires separate validation, and its final performance should be documented after completing the evaluation.

## 11. Expected Output

The system aims to provide:

- Predicted customer review themes.
- Predicted customer sentiment.
- Categorized customer feedback.
- Complaint distribution by theme.
- Weekly complaint summaries.
- Insights into frequently occurring customer issues.

Example:

| Customer Review | Theme | Sentiment |
|---|---|---|
| Food arrived cold. | cold_food | negative |
| Delivery was delayed. | late_delivery | negative |
| The food was delicious. | other | positive |
| The application keeps crashing. | app_issue | negative |

*Example predictions are illustrative.*

## 12. Business Applications

This project can be useful for:

- Food delivery companies.
- Restaurants and hospitality businesses.
- E-commerce platforms.
- Customer support departments.
- Customer experience management teams.

It helps organizations understand customer feedback, identify recurring problems, and prioritize areas for improvement.

## 13. Future Enhancements

Possible future improvements include:

- Implementing a keyword-based classification approach.
- Comparing keyword-based classification with machine learning models.
- Improving sentiment classification performance.
- Experimenting with advanced NLP models such as BERT.
- Integrating LLM-based customer feedback summarization.
- Developing automated weekly complaint reports.
- Building an interactive dashboard for visualizing customer feedback.
- Supporting multilingual customer reviews.
- Integrating real-time review analysis.

## 14. Installation and Setup

### Prerequisites

- Python 3.9 or above.
- pip (Python package manager).
- Jupyter Notebook.
- Git (optional).

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project Directory

```bash
cd AZ4C.AI
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Jupyter Notebook

```bash
jupyter notebook
```

Open `eda.ipynb` to explore the dataset and perform exploratory analysis.

### Step 7: Run Automated Tests

```bash
pytest
```

*Note: The execution commands for model training and classification should be added after confirming the actual entry points and functions in the project code.*

## 15. Project Status

The project has progressed through dataset inspection, exploratory data analysis, TF-IDF feature extraction, and experimentation with Naive Bayes and Logistic Regression.

The reported theme classification result is 91.67%.

Further work includes completing sentiment evaluation, comparing keyword-based and machine learning approaches, and implementing and validating the remaining reporting functionality.

## 16. Conclusion

AZ4C.AI demonstrates how Natural Language Processing and Machine Learning can be applied to solve a real-world business problem.

By automatically analyzing customer feedback, identifying review themes, and understanding customer sentiment, the project aims to reduce manual analysis and provide meaningful insights.

The ultimate objective is to help businesses identify recurring customer complaints, understand customer satisfaction, and make informed decisions to improve their services.

---
