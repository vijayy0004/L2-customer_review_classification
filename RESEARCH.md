# Research Note — TiffinRocket Customer Complaints

## 1. What I Compared

I compared three approaches:

1. Keyword-Based Classification
2. Naive Bayes
3. Logistic Regression

### Dataset and Evaluation

- Total reviews: 1,580
- Labelled reviews: 600
- Unlabelled reviews: 980
- Training reviews: 480
- Testing reviews: 120
- Train-test split: 80:20
- Random state: 42
- Theme-stratified split
- The same test records were used for theme and sentiment evaluation.

### Results

| Approach | Theme Accuracy | Sentiment Accuracy |
|---|---:|---:|
| Keyword-Based | 44.17% | 49.17% |
| Naive Bayes | 73.33% | 89.17% |
| Logistic Regression | 91.67% | 89.17% |

### Logistic Regression Metrics

Theme classification:
- Accuracy: 91.67%
- Macro Precision: 0.89
- Macro Recall: 0.92
- Macro F1-score: 0.90
- Weighted F1-score: 0.92

Sentiment classification:
- Accuracy: 89.17%
- Macro Precision: 0.90
- Macro Recall: 0.86
- Macro F1-score: 0.87
- Weighted F1-score: 0.89

### Cost and Time

- Keyword-based method: ₹0 direct API cost.
- Naive Bayes: ₹0 direct API cost.
- Logistic Regression: ₹0 direct API cost.
- Prediction time for 1,000 reviews: 0.0355 seconds.

All models run locally using Python and scikit-learn.

## 2. Labels

I used the 600 labelled reviews provided in the dataset.

I did not manually change the original dataset.

The remaining 980 unlabelled reviews were classified using the final trained models. These predictions were used for exploratory analysis and were not treated as verified ground-truth labels.

## 3. What I Chose and Why

I selected Logistic Regression because it achieved the highest theme accuracy of 91.67%.

For sentiment classification, Logistic Regression achieved 89.17% accuracy, equal to Naive Bayes. Its neutral-class recall was slightly higher in my evaluation.

It uses TF-IDF features and runs locally without requiring a paid external AI API.

## 4. Where It Goes Wrong

The model may make mistakes with:

- Sarcastic reviews.
- Hinglish expressions.
- Spelling mistakes and informal words.
- Reviews containing multiple complaints.
- Very short reviews with limited context.

Some labels in the supplied dataset may also be incorrect because the dataset labels were created manually.

## 5. One Number That Shows It Works

Logistic Regression achieved 91.67% theme accuracy on 120 labelled reviews that were not used during training.

It also achieved 89.17% sentiment accuracy on the same held-out reviews.
