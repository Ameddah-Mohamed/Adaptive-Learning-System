---
Lab: 05
Title: Lab: Logistic Regression for Text Classification with Binary and Multiclass Datasets
Notebook: 05/Lab5_NLP.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 05/Lab5_NLP.ipynb
---

# Lab 05: Lab: Logistic Regression for Text Classification with Binary and Multiclass Datasets

# Lab: Logistic Regression for Text Classification with Binary and Multiclass Datasets

### Introduction

In this lab, you will use logistic regression to classify text in both binary and multiclass settings, gaining hands-on experience with text preprocessing, feature extraction, and logistic regression modeling. You will work with two datasets:
1. **Binary sentiment classification** using the **IMDb Movie Reviews** dataset.
2. **Multiclass sentiment classification** using the **Amazon Fine Food Reviews** dataset.

By the end of this lab, you will:
1. Preprocess text data, including optional steps like stemming and lemmatization.
2. Extract features using TF-IDF, understanding its mathematical basis and seeing a small example.
3. Implement logistic regression for binary and multiclass classification using sklearn.
4. Use cross-validation and evaluate model performance on test sets.
5. Interpret model outputs and evaluate their performance.

---

### Datasets

1. **Binary Classification Dataset (IMDb Movie Reviews)**  
   - **Description:** 50,000 movie reviews labeled as positive or negative.
   - **Classes:** Positive, Negative


2. **Multiclass Classification Dataset (Amazon Fine Food Reviews)**  
   - **Description:** 50,000 food reviews with ratings from 1 to 5.
   - **Classes:** 1-star, 2-star, 3-star, 4-star, 5-star.

<!-- cell 1 | code -->
```python
!apt-get install unrar
!unrar x datasets.rar
!ls
```

### Exercise 1: Text Preprocessing and Dataset Exploration

**Goal:** Clean the text data, explore basic statistics, and apply optional text processing techniques.

#### Task:
1. **Load each dataset** and display basic statistics:
   - The number of instances per class.
   - Average number of words per review.
   - Vocabulary size (unique word count).

2. **Text Preprocessing** (for both datasets):
   - Convert text to lowercase.
   - Remove punctuation, numbers, and special characters.
   - Tokenize the text.
   - **Optional Steps**:
     - **Stemming**: Reduce words to their base form (e.g., `running` → `run`).
     - **Lemmatization**: Convert words to their root form using context (e.g., `better` → `good`).

#### Code Hints:
Use `nltk` for stemming and lemmatization (e.g., `PorterStemmer` for stemming and `WordNetLemmatizer` for lemmatization).

3. **Split the dataset** into training and testing sets.
   
4. **Visualize the dataset statistics**. Create plots to show the class distribution, average word count per review, and vocabulary size for each dataset.

<!-- cell 3 | code -->
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
import string
import re
def preprocess_text(text, stem=False, lemmatize=False):
    """
    Preprocess text data.

    Parameters:
    text (str): Input text to be preprocessed.
    stem (bool): Whether to apply stemming.
    lemmatize (bool): Whether to apply lemmatization.

    Returns:
    str: Preprocessed text.
    """
    # ... your code here


def load_and_preprocess_dataset(dataset_path, preprocess=False, stem=False, lemmatize=False):
    """
    Load and preprocess a dataset.

    Parameters:
    dataset_path (str): Path to the CSV file containing the dataset.
    preprocess (bool): Whether to preprocess the text data.
    stem (bool): Whether to apply stemming during preprocessing.
    lemmatize (bool): Whether to apply lemmatization during preprocessing.

    Returns:
    pandas.DataFrame: Preprocessed dataset.
    """
    # Load the dataset
    # ... your code here
        # Keep the original score as the label
    # ... your code here

    # Preprocess the text data (if specified)
    # ... your code here

def split_data(dataset, test_size=0.2, random_state=42):
    """
    Split the dataset into training and testing sets.

    Parameters:
    dataset (pandas.DataFrame): The dataset to split.
    test_size (float): Proportion of the dataset to include in the test split.
    random_state (int): Random state for reproducibility.

    Returns:
    tuple: (X_train, X_test, y_train, y_test)
    """
    # ... your code here

def display_statistics(dataset, dataset_name):
    """
    Display statistics for a dataset.

    Parameters:
    dataset (pandas.DataFrame): The dataset to analyze.
    dataset_name (str): Name of the dataset for labeling purposes.
    """
    # ... your code here


# Example usage
# ... your code here
```

<!-- cell 4 | code -->
```python
# Print the first 5 rows and statistics for both datasets
# ... your code here
```

### Exercise 2: Feature Extraction with TF-IDF

**Goal:** Represent text numerically using TF-IDF and understand how TF-IDF scoring works.

**TF-IDF Explanation**:
TF-IDF stands for **Term Frequency-Inverse Document Frequency**. It highlights words that are important in specific documents but less common across the entire dataset. This score is computed as follows:

- **Term Frequency (TF)**: Measures the frequency of a term in a document.
  $$ \text{TF}(w, d) = \frac{\text{count of } w \text{ in } d}{\text{total words in } d} $$

- **Inverse Document Frequency (IDF)**: Measures how unique a term is across all documents.
  $$ \text{IDF}(w) = \log \frac{N}{\text{DF}(w)} $$
  where $ N $ is the total number of documents, and $ \text{DF}(w) $ is the document frequency of $ w $.

Thus:
$$ \text{TF-IDF}(w, d) = \text{TF}(w, d) \times \text{IDF}(w) $$


We will use `sklearn.feature_extraction.text.TfidfVectorizer` to calculate TF-IDF.

#### Code Explanation:
- **`TfidfVectorizer`**:
  - **Input**: Raw text data.
  - **Output**: Sparse matrix of TF-IDF scores for each word.
  - **Parameters**: `max_features` (limits vocabulary size), `ngram_range` (for n-grams), `stop_words` (removes common words).

#### Task:
1. **TF-IDF Calculation**: Use sklearn TF-IDF vectorization on each dataset.
2. Print feature values for a few reviews.
3. What role do the parameters `max_features` and `ngram_range` play in the TF-IDF vectorization?

4. **New Document Transformation**:  
   Use the fitted `TfidfVectorizer` to transform a new given document into a TF-IDF vector.

<!-- cell 6 | code -->
```python
from sklearn.feature_extraction.text import TfidfVectorizer

def get_tfidf_features(X_train, X_test, max_features=5000, ngram_range=(1,1), sublinear_tf=False):
    """
    Extract TF-IDF features from training and test text data.

    Parameters:
    X_train (pd.Series): Training text data.
    X_test (pd.Series): Test text data.
    max_features (int): Maximum number of features to keep in the vocabulary. Default is 5000.
    ngram_range (tuple): The lower and upper boundary of the range of n-values for n-grams. Default is (1,1) for unigrams.
    sublinear_tf (bool): Apply sublinear term frequency scaling if True. Default is False.

    Returns:
    tuple: (train_tfidf, test_tfidf, tfidf)
        - train_tfidf (sparse matrix): TF-IDF feature matrix for the training data.
        - test_tfidf (sparse matrix): TF-IDF feature matrix for the test data.
        - tfidf (TfidfVectorizer): Fitted TfidfVectorizer object containing vocabulary and IDF values.

    Example:
    >>> X_train = pd.Series(["This is a sample sentence.", "Another example sentence."])
    >>> X_test = pd.Series(["This is a test sentence."])
    >>> train_tfidf, test_tfidf, tfidf = get_tfidf_features(X_train, X_test)
    >>> train_tfidf.shape
    (2, 5)  # Sparse matrix with 2 documents and 5 unique features
    """
    # ... your code here
def print_tfidf_vector(sent, sent_tfidf_vector, feature_names):
    """
    Print TF-IDF values for each word in the specified sentence.

    Parameters:
    sent (str): The sentence for which TF-IDF values are to be printed.
    sent_tfidf_vector (numpy.ndarray): The TF-IDF vector representation of the sentence (dense array).
    feature_names (list): List of feature names corresponding to TF-IDF features in the vectorizer.

    Example:
    >>> sent = "This is a sample sentence."
    >>> sent_tfidf_vector = array([[0.0, 0.5, 0.0, 0.7, 0.0]])
    >>> feature_names = ["sample", "sentence", "test", "this", "is"]
    >>> print_tfidf_vector(sent, sent_tfidf_vector, feature_names)

    Output:
    Words in sentence:
    ['This', 'is', 'a', 'sample', 'sentence.']
    Sorted words by TF-IDF score (highest to lowest) and vocabulary presence:
    Word: sample, TF-IDF: 0.5000, In Vocab: True
    Word: sentence, TF-IDF: 0.7000, In Vocab: True
    Word: this, TF-IDF: 0.0000, In Vocab: True
    Word: is, TF-IDF: 0.0000, In Vocab: True
    """
    # ... your code here


def transform_new_document(new_document, tfidf_vectorizer):
    """
    Transform a new document into a TF-IDF vector using a fitted TfidfVectorizer.

    Parameters:
    new_document (str): The new document (text) to be transformed into TF-IDF vector form.
    tfidf_vectorizer (TfidfVectorizer): A fitted TfidfVectorizer object containing the vocabulary and IDF values.

    Returns:
    numpy.ndarray: The TF-IDF vector (dense format) representation of the new document.

    Example:
    >>> new_document = "This is a new sentence for testing."
    >>> new_document_tfidf_vector = transform_new_document(new_document, tfidf)
    >>> new_document_tfidf_vector.shape
    (1, 5)  # Dense array with 1 document and 5 features
    """
    # ... your code here




# Example usage with amazon dataset
# ... your code here

# Get the feature names (vocab words) corresponding to the TF-IDF features for amazon
# ... your code here

# Select the first sentence from the training set
# ... your code here

# New document to transform
# ... your code here
```

### Exercise 3: Logistic Regression with Detailed Equations

**Goal:** Implement logistic regression for binary and multiclass cases, understanding each step and the underlying equations.

#### Logistic Regression for Binary Classification

For binary classification, logistic regression models the probability that a given input $x$ belongs to class 1. The model predicts:
$$ P(y = 1 | x) = \sigma(w^T x + b) $$
where:
- $w$ is the weight vector,
- $x$ is the feature vector (TF-IDF representation),
- $b$ is the bias term,
- $ \sigma(z) = \frac{1}{1 + e^{-z}} $ is the sigmoid function.

The **cross-entropy loss** for binary logistic regression is:
$$ L(y, \hat{y}) = -\left( y \log(\hat{y}) + (1 - y) \log(1 - \hat{y}) \right) $$
where $ \hat{y} = P(y = 1 | x) $.

#### Logistic Regression for Multiclass Classification

For multiclass, logistic regression uses the **softmax function**:
$$ P(y = k | x) = \frac{e^{w_k^T x + b_k}}{\sum_{j=1}^{K} e^{w_j^T x + b_j}} $$
where $K$ is the number of classes (4 for Amazon reviews).

The **cross-entropy loss** for multiclass is:
$$ L(y, \hat{y}) = -\sum_{k=1}^{K} y_k \log(\hat{y}_k) $$
where $y_k$ is a binary indicator for the true class.

#### Code Explanation:
- **`LogisticRegression`**:
  - For binary: `LogisticRegression(solver='liblinear')`
  - For multiclass: `LogisticRegression(multi_class='multinomial', solver='lbfgs')`
  - **Input**: TF-IDF features, labels.
  - **Output**: Predicted probabilities.

#### Task:
1. Train sklearn logistic regression model on the IMDb dataset (binary).
2. Train sklearn logistic regression model on the Amazon dataset (multiclass).
3. Report precision,recall,fscore results for each dataset.

<!-- cell 8 | code -->
```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import numpy as np

def binary_logistic_regression(X_train, y_train, X_test, y_test):
    """
    Implement binary logistic regression.

    Parameters:
    X_train (sparse matrix): Training features.
    y_train (np.ndarray): Training labels.
    X_test (sparse matrix): Test features.
    y_test (np.ndarray): Test labels.

    Returns:
    tuple: (model, y_pred, y_prob)
        model (LogisticRegression): Trained logistic regression model.
        y_pred (np.ndarray): Predicted labels on the test set.
        y_prob (np.ndarray): Predicted probabilities on the test set.
    """
    # ... your code here


def multiclass_logistic_regression(X_train, y_train, X_test, y_test):
    """
    Implement multiclass logistic regression.

    Parameters:
    X_train (sparse matrix): Training features.
    y_train (np.ndarray): Training labels.
    X_test (sparse matrix): Test features.
    y_test (np.ndarray): Test labels.

    Returns:
    tuple: (model, y_pred, y_prob)
        model (LogisticRegression): Trained logistic regression model.
        y_pred (np.ndarray): Predicted labels on the test set.
        y_prob (np.ndarray): Predicted probabilities on the test set.
    """
    # ... your code here

# Example usage
# Assuming 'train_tfidf', 'test_tfidf', 'y_train', 'y_test' are available

# # Train and evaluate binary logistic regression
# ... your code here

# # Train and evaluate multiclass logistic regression
# ... your code here


# # Evaluation metrics for binary logistic regression
# ... your code here


# # Evaluation metrics for multiclass logistic regression
# ... your code here
```

#### Using Train and Test Sets

1. Train models on training data, predict on test data.
2. Compute metrics: accuracy, precision, recall, F1-score.

#### Cross-Validation

1. Perform 5-fold CV with `cross_val_score` for both models.
2. Record mean and standard deviation of CV scores and report accuracy, precision, recall, F1-score for each CV.

<!-- cell 10 | code -->
```python
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression
import numpy as np
from sklearn.metrics import classification_report, accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split


def evaluate_model(X_train, y_train, X_test, y_test, num_classes=2):
    """
    Train a logistic regression model and evaluate it on the test set.

    Parameters:
    X_train, X_test: Training and testing feature sets.
    y_train, y_test: Training and testing labels.
    num_classes (int): Number of classes (2 for binary, >2 for multiclass).

    Returns:
    None: Prints the classification report and accuracy metrics.
    """
    # Initialize the logistic regression model based on binary or multiclass classification
    # ... your code here



def evaluate_cross_validation(X, y, num_classes=2, num_folds=5):
    """
    Perform cross-validation on the logistic regression model with detailed logging.

    Parameters:
    X (sparse matrix or ndarray): Features.
    y (np.ndarray): Labels.
    num_classes (int): Number of classes (2 for binary, more than 2 for multiclass).
    num_folds (int): Number of cross-validation folds.

    Returns:
    list: Cross-validation accuracy scores for each fold.
    """

    # ... your code here


# # Evaluate binary logistic regression on IMDB dataset
# ... your code here

# # Evaluate multiclass logistic regression on Amazon dataset
# ... your code here


# # Example usage for binary classification
# ... your code here

# # Example usage for multiclass classification
# ... your code here
```

## A detailed example illustrating how tf-idf works

In this improved example, we'll use a small corpus consisting of four words: **"apple"**, **"banana"**, **"fruit"**, and **"eat"**. We will adjust the word frequencies across sentences to ensure that the TF-IDF values for words differ more significantly, so that some words have higher importance than others. To achieve this, we will duplicate certain words in the sentences to manipulate their frequency.

### Step 1: Preprocess and Tokenize the Corpus

The vocabulary we are using is: `["apple", "banana", "fruit", "eat"]`.

#### Sentences:
1. **Sentence 1**: "I eat apple apple"
2. **Sentence 2**: "Banana fruit fruit fruit"
3. **Sentence 3**: "Eat fruit apple"
4. **Sentence 4**: "Banana apple eat eat"

### Step 2: Construct the Term Frequency (TF)

The Term Frequency (TF) for each word is calculated as the number of times a word appears in a sentence divided by the total number of words in that sentence.

**Term Frequency (TF)**: Measures the frequency of a term in a document.
  $$ \text{TF}(w, d) = \frac{\text{count of } w \text{ in } d}{\text{total words in } d} $$

#### Sentence 1: "I eat apple apple"
- Total words: 4
- Word occurrences:
  - "apple" occurs 2 times
  - "eat" occurs 1 time
  - "banana" and "fruit" are absent

TF values for Sentence 1:
- $TF(\text{apple}) = \frac{2}{4} = 0.5$
- $TF(\text{eat}) = \frac{1}{4} = 0.25$
- $TF(\text{banana}) = 0$
- $TF(\text{fruit}) = 0$

#### Sentence 2: "Banana fruit fruit fruit"
- Total words: 4
- Word occurrences:
  - "banana" occurs 1 time
  - "fruit" occurs 3 times

TF values for Sentence 2:
- $TF(\text{apple}) = 0$
- $TF(\text{eat}) = 0$
- $TF(\text{banana}) = \frac{1}{4} = 0.25$
- $TF(\text{fruit}) = \frac{3}{4} = 0.75$

#### Sentence 3: "Eat fruit apple"
- Total words: 3
- Word occurrences:
  - "apple" occurs 1 time
  - "fruit" occurs 1 time
  - "eat" occurs 1 time

TF values for Sentence 3:
- $TF(\text{apple}) = \frac{1}{3} \approx 0.333$
- $TF(\text{eat}) = \frac{1}{3} \approx 0.333$
- $TF(\text{banana}) = 0$
- $TF(\text{fruit}) = \frac{1}{3} \approx 0.333$

#### Sentence 4: "Banana apple eat eat"
- Total words: 4
- Word occurrences:
  - "apple" occurs 1 time
  - "banana" occurs 1 time
  - "eat" occurs 2 times

TF values for Sentence 4:
- $TF(\text{apple}) = \frac{1}{4} = 0.25$
- $TF(\text{eat}) = \frac{2}{4} = 0.5$
- $TF(\text{banana}) = \frac{1}{4} = 0.25$
- $TF(\text{fruit}) = 0$

### Step 3: Calculate the Inverse Document Frequency (IDF)

The Inverse Document Frequency (IDF) is calculated using the following formula:

$$
IDF(w) = \log\left(\frac{N}{df(w)}\right)
$$

where:
- $N$ is the total number of documents (sentences).
- $df(w)$ is the number of sentences in which the word $w$ appears.

#### Calculate the IDF for each word:

1. **apple** appears in 3 sentences (Sentence 1, Sentence 3, Sentence 4).
   - $df(\text{apple}) = 3$
   - $IDF(\text{apple}) = \log\left(\frac{4}{3}\right) \approx 0.288$

2. **banana** appears in 2 sentences (Sentence 2, Sentence 4).
   - $df(\text{banana}) = 2$
   - $IDF(\text{banana}) = \log\left(\frac{4}{2}\right) = \log(2) \approx 0.693$

3. **fruit** appears in 2 sentences (Sentence 2, Sentence 3).
   - $df(\text{fruit}) = 2$
   - $IDF(\text{fruit}) = \log\left(\frac{4}{2}\right) \approx 0.693$

4. **eat** appears in 3 sentences (Sentence 1, Sentence 3, Sentence 4).
   - $df(\text{eat}) = 3$
   - $IDF(\text{eat}) = \log\left(\frac{4}{3}\right) \approx 0.288$

### Step 4: Calculate the TF-IDF

Now, we calculate the TF-IDF for each word in each sentence using the formula:

$$
TF\text{-}IDF(w, d) = TF(w, d) \times IDF(w)
$$

#### Sentence 1: "I eat apple apple"

- $TF\text{-}IDF(\text{apple}, \text{Sentence 1}) = 0.5 \times 0.288 \approx 0.144$
- $TF\text{-}IDF(\text{eat}, \text{Sentence 1}) = 0.25 \times 0.288 \approx 0.072$
- $TF\text{-}IDF(\text{banana}, \text{Sentence 1}) = 0$
- $TF\text{-}IDF(\text{fruit}, \text{Sentence 1}) = 0$

#### Sentence 2: "Banana fruit fruit fruit"

- $TF\text{-}IDF(\text{apple}, \text{Sentence 2}) = 0$
- $TF\text{-}IDF(\text{eat}, \text{Sentence 2}) = 0$
- $TF\text{-}IDF(\text{banana}, \text{Sentence 2}) = 0.25 \times 0.693 \approx 0.173$
- $TF\text{-}IDF(\text{fruit}, \text{Sentence 2}) = 0.75 \times 0.693 \approx 0.520$

#### Sentence 3: "Eat fruit apple"

- $TF\text{-}IDF(\text{apple}, \text{Sentence 3}) = 0.333 \times 0.288 \approx 0.096$
- $TF\text{-}IDF(\text{eat}, \text{Sentence 3}) = 0.333 \times 0.288 \approx 0.096$
- $TF\text{-}IDF(\text{banana}, \text{Sentence 3}) = 0$
- $TF\text{-}IDF(\text{fruit}, \text{Sentence 3}) = 0.333 \times 0.693 \approx 0.231$

#### Sentence 4: "Banana apple eat eat"

- $TF\text{-}IDF(\text{apple}, \text{Sentence 4}) = 0.25 \times 0.288 \approx 0.072$
- $TF\text{-}IDF(\text{eat}, \text{Sentence 4}) = 0.5 \times 0.288 \approx 0.144$
- $TF\text{-}IDF(\text{banana}, \text{Sentence 4}) = 0.25 \times 0.693 \approx 0.173$
- $TF\text{-}IDF(\text{fruit}, \text{Sentence 4}) = 0$

### Step 5: Summary of Results

Here is the summary of the TF-IDF values for each word in the sentences:

| Word   | Sentence 1 | Sentence 2 | Sentence 3 | Sentence 4 |
|--------|------------|------------|------------|------------|
| apple  | 0.144      | 0          | 0.096      | 0.072      |
| banana | 0          | 0.173      | 0          | 0.173      |
| fruit  | 0          | 0.520      | 0.231      | 0          |
| eat    | 0.072      | 0          | 0.096      | 0.144      |

### Step 6: Explanation of the TF-IDF Distribution

- **apple** has moderate importance in sentences where it appears, with highest weight in Sentence 1 due to its double occurrence.
- **banana** has consistent higher importance in both sentences where it appears due to its rarity (appears in only 2 sentences).
- **fruit** has the highest importance in Sentence 2 due to both its relative rarity (2 sentences) and high frequency within that sentence (3 occurrences).
- **eat** shows moderate importance across its appearances, with highest weight in Sentence 4 due to its double occurrence.