### How to Run the Project

1. Install Python 3.10 or newer.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Generate the dataset using the command provided in the assignment:

   ```bash
   python data/generate.py --me vijaybhosale0045@gmail.com
   ```

4. Run the tests:

   ```bash
   python -m pytest -v
   ```

5. Run the weekly complaint report:

   ```bash
   python weekly_reports.py
   ```

### What Was Difficult

The main challenge was classifying real customer reviews containing spelling mistakes, Hinglish, sarcasm and multiple complaints.

The keyword-based method was not effective enough because it depended on predefined words.

I compared Naive Bayes and Logistic Regression using TF-IDF features and selected Logistic Regression for the final implementation.

### What I Would Improve

With more time, I would:

- Collect more manually labelled reviews.
- Improve sarcasm and Hinglish detection.
- Improve classification of reviews with multiple complaints.
- Test more machine learning models.
- Add a simple dashboard to display weekly complaint trends.

### AI Tool Usage

I used ChatGPT as a learning and development assistant to understand the assignment, discuss machine learning approaches, write and review code, and understand errors.

I ran the code, inspected the outputs, and tested the implementation myself.
