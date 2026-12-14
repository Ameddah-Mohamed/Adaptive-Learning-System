---
Lab: 04
Title: **Lab 4: Naïve Bayes, Text Classification, and Sentiment Analysis**
Notebook: 04/Lab4_NLP.ipynb
Source_Type: Lab
Version: student
Visibility: student_safe
Student_Source: 04/Lab4_NLP.ipynb
---

# Lab 04: **Lab 4: Naïve Bayes, Text Classification, and Sentiment Analysis**

# **Lab 4: Naïve Bayes, Text Classification, and Sentiment Analysis**

## Objectives
In this lab, you will learn about:

- Implementing Naïve Bayes classifiers for text classification
- Handling text preprocessing and feature extraction
- Building sentiment analysis models
- Evaluating classification performance
- Working with English and Arabic texts

# Exercise 1: Basic Text Classification with Multinomial Naïve Bayes

## Objective
Implement a basic Multinomial Naïve Bayes classifier for binary text classification on movie reviews.

---

### Tasks:

#### Task 1: Load and Preprocess the Dataset
1. **Dataset**: Use the IMDB movie reviews dataset, which contains movie reviews labeled as positive or negative.
2. **Exploration Steps**:
   - Load the dataset and print the total number of instances.
   - Print the number of instances in each class (positive and negative).
   - Display a few sample reviews from each class to understand the data.

3. **Data Preprocessing**:
   - Split the reviews into training and test sets (80% and 20%).
   - Create a vocabulary from the training data.
   - Convert the texts into a **bag-of-words** (BoW) representation by counting occurrences of each word in the vocabulary.
   

#### Task 2: Implement the Multinomial Naïve Bayes Classifier from Scratch

The **Multinomial Naïve Bayes** classifier uses Bayes' theorem to classify a document by calculating the probability of each class given the words in the document.

---

### Explanation and Equations

1. **Bayes’ Theorem for Classification**

   For a given review $ \mathbf{x} $, we assign it to the class $ c $ that maximizes the posterior probability $ P(c \mid \mathbf{x}) $:

   $$
   \hat{y} = \arg \max_{c \in C} P(c \mid \mathbf{x})
   $$

   Using Bayes' theorem, we get:

   $$
   P(c \mid \mathbf{x}) = \frac{P(\mathbf{x} \mid c) \cdot P(c)}{P(\mathbf{x})}
   $$

   Since $ P(\mathbf{x}) $ is constant across classes, we can simplify to:

   $$
   P(c \mid \mathbf{x}) \propto P(\mathbf{x} \mid c) \cdot P(c)
   $$

2. **Calculate Prior Probabilities $ P(c) $**

   The prior probability $ P(c) $ is the probability of each class $ c $ in the training set:

   $$
   P(c) = \frac{\text{number of documents in class } c}{\text{total number of documents}}
   $$

3. **Calculate Conditional Probabilities $ P(\text{word} \mid c) $**

   - The conditional probability $ P(\text{word} \mid c) $ represents the likelihood of each word appearing in a document given the class.

   - For a word $ w_i $ in a document, we calculate $ P(w_i \mid c) $ as follows, using **Laplace smoothing** to handle zero probabilities:

     $$
     P(w_i \mid c) = \frac{\text{count of } w_i \text{ in documents of class } c + \alpha}{\text{total words in class } c + \alpha \cdot V}
     $$

     where:
     - $ \alpha $ is a smoothing parameter (commonly set to 1 for Laplace smoothing).
     - $ V $ is the total number of unique words in the vocabulary.

4. **Prediction Using Log Probabilities**

   For a new review $ \mathbf{x} $, the classifier computes the log probability of each class to prevent underflow:

   $$
   \log P(c \mid \mathbf{x}) = \log P(c) + \sum_{i=1}^{n} x_i \cdot \log P(w_i \mid c)
   $$

   - Here, $ x_i $ represents the count of word $ w_i $ in the review $ \mathbf{x} $.
   - The class with the highest log probability is assigned as the predicted class.

---

#### Task 3: Evaluate the Classifier

1. **Evaluation Metrics**:
   - Calculate accuracy, precision, recall, and F1 score on the test set.
2. **Confusion Matrix**:
   - Generate a confusion matrix to visualize classification results and highlight areas of improvement.
3. **Comparison**:
   - Compare the results with and without stopword removal to understand its impact on classification performance.
   - Compare the results with and without the usage of either stemming or lemmatization to understand their impact on classification performance.

<!-- cell 2 | code -->
```python
import nltk
nltk.download('punkt')    # For tokenization
nltk.download('stopwords') # For stopwords removal
nltk.download('wordnet')  # For lemmatization
```

<!-- cell 3 | code -->
```python
"""
IMDB Movie Review Sentiment Analysis using Naive Bayes
"""

import re
import csv
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import math

def preprocess_text(text, stopwords_dict, remove_stopwords=True, stem=False, lemmatize=False):
    """
    Purpose:
        Transforms raw text into a cleaned list of tokens suitable for machine learning.

    Algorithm Steps:
        1. Remove HTML tags using regex pattern
        2. Convert text to lowercase
        3. Extract only words using regex pattern (word boundaries)
        4. Apply optional filtering and normalization

    Arguments:
        text (str): Raw text input (e.g., "This movie was GREAT! <br />")
        stopwords_dict (set): Set of stopwords to remove (e.g., {"this", "was"})
        remove_stopwords (bool): Whether to filter out common words
        stem (bool): Whether to reduce words to their root form (e.g., "running" -> "run")
        lemmatize (bool): Whether to reduce words to their dictionary form

    Returns:
        list: Processed words (e.g., ["movie", "great"])

    Example:
        >>> text = "This movie was GREAT! <br /><br /> I really enjoyed it."
        >>> stopwords_dict = {"this", "was", "i", "really", "it"}
        >>> preprocess_text(text, stopwords_dict, remove_stopwords=True)
        ["movie", "great", "enjoyed"]
    """
    # Remove HTML tags
    # Your code here
    # ... your code here
    # Convert to lowercase
    # ... your code here
    # Your code here

    # Tokenize words using regex
    # ... your code here

    # Remove stopwords
    # ... your code here
    # Apply stemming or lemmatization if needed
    # ... your code here
   # Remove stopwords
    # ... your code here

def load_imdb_data(file_path):
    """
    Purpose:
        Loads and preprocesses the IMDB dataset from a CSV file, splitting it into training and test sets.

    File Format Requirements:
        CSV file with two columns:
        1. 'review': Text of the movie review
        2. 'sentiment': 'positive' or 'negative'

    Algorithm Steps:
        1. Initialize empty lists for reviews and labels
        2. Load stopwords for preprocessing
        3. Read CSV file line by line:
           - Preprocess each review
           - Convert sentiment labels to binary format
        4. Split data into training (80%) and test (20%) sets

    Arguments:
        file_path (str): Path to the IMDB dataset CSV file

    Returns:
        tuple: (X_train, X_test, y_train, y_test)
        - X_train, X_test: Lists of preprocessed review tokens
        - y_train, y_test: Lists of corresponding sentiment labels

    Example:
        >>> X_train, X_test, y_train, y_test = load_imdb_data("IMDB Dataset.csv")
        >>> print(X_train[0][:5])  # First 5 words of first review
        ["wonderful", "film", "great", "acting", "plot"]
        >>> print(y_train[0])
        "pos"
    """
    # ... your code here

    # Load stopwords
    # ... your code here

    # Read CSV file
    # ... your code here
            # Process review text
            # ... your code here

            # Convert sentiment labels
            # ... your code here

    # Split into train (80%) and test (20%) sets
    # ... your code here

class SimpleNaiveBayes:
    """
    Multinomial Naive Bayes classifier for text classification.

    Mathematical Foundation:
        Naive Bayes uses Bayes' Theorem: P(c|d) = P(c) * P(d|c) / P(d)
        where:
        - P(c|d) is probability of class c given document d
        - P(c) is prior probability of class c
        - P(d|c) is probability of document d given class c
        - P(d) is probability of document d

        For text classification:
        1. P(c) = number of documents in class c / total documents
        2. P(w|c) = (count of word w in class c + 1) / (total words in class c + |V|)
           where |V| is vocabulary size (Laplace smoothing)
        3. P(d|c) = product of P(w|c) for each word w in document d

    Log Probability:
        We use log probabilities to prevent underflow:
        log(P(c|d)) = log(P(c)) + sum(log(P(w|c))) for each word w in d
    """

    def __init__(self):
        """
        Initialize the classifier with empty data structures:
        - class_priors: Dictionary storing P(c) for each class
        - word_probs: Dictionary storing P(w|c) for each word and class
        - vocabulary: Set of all unique words in training data
        """
        # ... your code here

    def fit(self, documents, labels):
        """
        Purpose:
            Train the Naive Bayes classifier on the given documents.

        Mathematical Steps:
            1. Calculate class priors P(c):
               P(c) = count(documents in class c) / total documents

            2. Build vocabulary:
               Create set of all unique words across all documents

            3. Calculate word probabilities P(w|c) with Laplace smoothing:
               P(w|c) = (count(w in class c) + 1) / (total words in c + |V|)
               where |V| is vocabulary size

        Arguments:
            documents (list): List of preprocessed documents [[word1, word2, ...], ...]
            labels (list): List of corresponding labels ["pos", "neg", ...]

        Example:
            >>> docs = [["great", "movie"], ["terrible", "film"]]
            >>> labels = ["pos", "neg"]
            >>> classifier.fit(docs, labels)
            >>> print(classifier.class_priors)
            {"pos": 0.5, "neg": 0.5}
        """
        # Step 1: Count documents per class and calculate priors
        # ... your code here
         # Count how many documents in each class
        # ... your code here
    
        # Calculate P(c) = count(class c) / total documents
        # ... your code here
            
        # Step 2: Create vocabulary of all unique words
        # ... your code here
        # Step 3 : calculate word probabilities with laplace smoothing
        # ... your code here
                # Count this word for this class
                # ... your code here

         # P(w|c) = (count(w in class c) + 1) / (total words in c + |V|)
        # ... your code here
             
        


    def predict(self, documents):
        """
        Purpose:
            Predict class labels for given documents using the trained model.

        Mathematical Steps:
            For each document and class, calculate:
            log(P(c|d)) = log(P(c)) + sum(log(P(w|c)))

            1. Start with log of class prior: log(P(c))
            2. Add log probabilities of each word: sum(log(P(w|c)))
            3. Select class with highest log probability

        Arguments:
            documents (list): List of preprocessed documents to classify

        Returns:
            list: Predicted labels for each document

        Example:
            >>> docs = [["amazing", "movie"], ["terrible", "waste"]]
            >>> classifier.predict(docs)
            ["pos", "neg"]
        """
        # ... your code here
                # Start with log prior
                # ... your code here
                # Add log probabilities of each word
                # ... your code here
            # Select class with highest score
            # ... your code here

        # ... your code here

def analyze_reviews(documents, labels):
    """
    Purpose:
        Calculate statistical metrics about review lengths for each sentiment class.

    Statistical Metrics:
        - Minimum length
        - Maximum length
        - Average length
        - Total number of reviews

    Arguments:
        documents (list): List of preprocessed documents
        labels (list): List of corresponding sentiment labels

    Returns:
        dict: Dictionary containing statistics for each class

    Example:
        >>> docs = [["great", "movie"], ["terrible", "waste", "time"]]
        >>> labels = ["pos", "neg"]
        >>> analyze_reviews(docs, labels)
        {
            "pos": {"min": 2, "max": 2, "avg": 2.0, "total_reviews": 1},
            "neg": {"min": 3, "max": 3, "avg": 3.0, "total_reviews": 1}
        }
    """
    # ... your code here

def get_top_words(classifier, n=10):
    """
    Purpose:
        Identify the most indicative words for each sentiment class based on their probabilities.

    Algorithm Steps:
        1. For each class (positive/negative):
           - Sort words by their conditional probability P(w|c)
           - Select top n words with highest probabilities

    Arguments:
        classifier (SimpleNaiveBayes): Trained classifier instance
        n (int): Number of top words to return for each class

    Returns:
        dict: Dictionary with top words and their probabilities for each class

    Example:
        >>> top_words = get_top_words(classifier, n=2)
        >>> print(top_words)
        {
            "pos": [("great", 0.1), ("amazing", 0.08)],
            "neg": [("terrible", 0.1), ("boring", 0.07)]
        }
    """
    # ... your code here
        # Sort words by their probabilities for this class
        # ... your code here
        # Select top n words
        # ... your code here

    # ... your code here

def print_detailed_analysis(classifier, X_test, y_test, stats, top_words):
    """
    Purpose:
        Generate and display a comprehensive analysis of the classifier's performance
        and dataset characteristics.

    Output Metrics:
        1. Use Classification Report from sklearn.metrics
           - Precision: True positives / (True positives + False positives)
           - Recall: True positives / (True positives + False negatives)
           - F1-score: 2 * (Precision * Recall) / (Precision + Recall)
        2. Dataset Statistics:
           - Review counts and length distributions by sentiment
        3. Most indicative words by sentiment

    Arguments:
        classifier (SimpleNaiveBayes): Trained classifier
        X_test (list): Test set reviews
        y_test (list): Test set labels
        stats (dict): Review statistics
        top_words (dict): Most indicative words by sentiment
    """
    # Predict on test set
    # ... your code here
    # Print classification report
    # ... your code here
    # Print dataset statistics
    # ... your code here
    # Print most indicative words
    # ... your code here


# Main execution
# ... your code here
    # Load and preprocess IMDB dataset
    # ... your code here

    # Train classifier
    # ... your code here

    # Analyze reviews
    # ... your code here

    # Get top words
    # ... your code here

    # Print detailed analysis
    # ... your code here
```

# Exercise 2: Sentiment Analysis with Binary Naïve Bayes

## Objective
Implement Binary Naïve Bayes for sentiment analysis and compare the results to those obtained in exercise 1.

---

### Tasks:

#### Task 1: Load and Explore the Dataset
Use the same dataset as in exercise 1.

---

### Task 2: Implement Multinomial Naïve Bayes (NB) and Binary Naïve Bayes Classifiers

#### Explanation and Equations

**Binary Naïve Bayes Classifier**

The **Binary Naïve Bayes classifier** uses the presence or absence of a word, rather than its frequency, for prediction.

- **Binary Likelihood** $ P(w_i \mid c) $:

  Instead of counting occurrences, Binary NB only considers whether each word is present in the instance (1 if present, 0 if absent):

  $$
  P(w_i \mid c) = \frac{\text{number of reviews in class } c \text{ containing } w_i + \alpha}{\text{total reviews in class } c + 2 \alpha}
  $$

  Here, $\alpha$ is a smoothing parameter that helps to handle the cases where a word might not appear in a given class. This prevents zero probabilities for unseen words, thus ensuring that all words have a chance to contribute to the predictions.

- **Prediction**: For a review, predict the class using the same maximization rule but with presence/absence values:

  $$
  \hat{y} = \arg \max_{c \in C} \left( \log P(c) + \sum_{i=1}^{n} \text{presence}(w_i) \cdot \log P(w_i \mid c) \right)
  $$

---

### Task 3: Compare Performance of Both Classifiers

1. **Evaluation Metrics**:
   - Calculate accuracy, precision, recall, and F1 score for both classifiers on the test set.

2. **Analyze Word Contributions**:
   - For each model, identify which words are most strongly associated with positive or negative sentiment by examining the conditional probabilities $ P(w_i \mid c) $.

3. **Binary NB vs. Multinomial NB**:
   - Identify cases where Binary NB performs better or worse than Multinomial NB and explain potential reasons based on word presence vs. frequency effects.

<!-- cell 5 | code -->
```python
"""
IMDB Movie Review Sentiment Analysis using Binary Naive Bayes
"""

import re
import csv
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import math
from collections import defaultdict

def preprocess_text(text, stopwords_dict, lemmatize=False):
    """
    Purpose:
        Transforms raw text into a set of unique tokens for binary representation.

    Algorithm Steps:
        1. Remove HTML tags
        2. Convert to lowercase
        3. Extract words using regex
        4. Remove stopwords
        5. Lemmatize words (optional)
        6. Convert to set for binary representation

    Arguments:
        text (str): Raw review text
        stopwords_dict (set): Set of stopwords to remove
        lemmatize (bool): Whether to apply lemmatization

    Returns:
        set: Unique processed words

    Example:
        >>> text = "This movie was great! The movie was amazing! <br />"
        >>> stopwords_dict = {"this", "was", "the"}
        >>> preprocess_text(text, stopwords_dict)
        {"movie", "great", "amazing"}  # Duplicates removed automatically
    """
    # Remove HTML tags  
    # ... your code here
    # Convert to lowercase
    # ... your code here
    # Tokenize words using regex
    # ... your code here
    # Remove stopwords
    # ... your code here
    # Apply lemmatization if needed
    # ... your code here


def load_imdb_data_binary(file_path):
    """
    Purpose:
        Loads IMDB dataset and converts reviews to binary word presence representation.

    File Format Requirements:
        Same as Exercise 1: CSV with 'review' and 'sentiment' columns

    Algorithm Steps:
        1. Load stopwords
        2. Process each review to get unique words (binary presence)
        3. Split into train/test sets

    Arguments:
        file_path (str): Path to IMDB dataset CSV

    Returns:
        tuple: (X_train, X_test, y_train, y_test)
        - X_train, X_test: Lists of sets containing unique words
        - y_train, y_test: Lists of sentiment labels

    Example:
        >>> X_train, X_test, y_train, y_test = load_imdb_data_binary("IMDB Dataset.csv")
        >>> print(X_train[0])  # First review's unique words
        {"wonderful", "film", "great", "acting", "plot"}
    """
    # ... your code here
            # Get unique words (binary presence)
            # ... your code here

    # ... your code here

class BinaryNaiveBayes:
    """
    Binary Naive Bayes classifier for text classification.

    Mathematical Foundation:
        Uses Bayes' Theorem with binary word presence:
        P(c|d) ∝ P(c) * ∏ P(w|c) for w in d

        Key differences from Multinomial NB:
        1. P(w|c) = (docs containing w in class c + α) / (docs in class c + 2α)
           where α is smoothing parameter (typically 1)
        2. Only considers word presence (1 or 0), not frequency

    Log Probability:
        log(P(c|d)) = log(P(c)) + ∑ log(P(w|c)) for w in d
    """

    def __init__(self, alpha=1.0):
        """
        Initialize classifier with smoothing parameter alpha.

        Data structures:
        - class_priors: P(c) for each class
        - word_presence: Count of documents containing each word by class
        - class_docs: Number of documents in each class
        - vocabulary: All unique words
        """
        # ... your code here

    def fit(self, documents, labels):
        """
        Purpose:
            Train Binary Naive Bayes on document sets.

        Mathematical Steps:
            1. Calculate P(c) = docs in class / total docs
            2. For each word w and class c:
               P(w|c) = (docs with w in c + α) / (docs in c + 2α)

        Arguments:
            documents (list): List of sets containing unique words
            labels (list): Corresponding sentiment labels

        Example:
            >>> docs = [{"great", "movie"}, {"terrible", "waste"}]
            >>> labels = ["pos", "neg"]
            >>> classifier.fit(docs, labels)
        """
        # ... your code here

        # Count documents per class
        # ... your code here
        # Calculate class priors P(c)   
        # ... your code here
        # Build vocabulary and count word presence
        # ... your code here
        # Calculate word probabilities P(w|c) with Laplace smoothing
        # ... your code here
    def predict(self, documents):
        """
        Purpose:
            Predict class labels using binary word presence.

        Mathematical Steps:
            For each doc and class, calculate:
            log(P(c|d)) = log(P(c)) + ∑ log(P(w|c))
            where w are present words only

        Arguments:
            documents (list): List of sets containing unique words

        Returns:
            list: Predicted labels

        Example:
            >>> docs = [{"amazing", "film"}, {"boring", "waste"}]
            >>> classifier.predict(docs)
            ["pos", "neg"]
        """
        # ... your code here

def get_distinctive_words(classifier, n=10):
    """
    Purpose:
        Find words most strongly associated with each sentiment.

    Algorithm Steps:
        1. For each word, calculate presence ratio:
           ratio = P(w|pos) / P(w|neg)
        2. Sort words by ratio for each class

    Arguments:
        classifier (BinaryNaiveBayes): Trained classifier
        n (int): Number of top words to return

    Returns:
        dict: Top distinctive words and their ratios by class

    Example:
        >>> words = get_distinctive_words(classifier, n=2)
        >>> print(words)
        {
            "pos": [("excellent", 5.2), ("amazing", 4.8)],
            "neg": [("terrible", 4.1), ("boring", 3.9)]
        }
    """
    # ... your code here
        # Sort words by their probabilities for this class
        # ... your code here
        # Select top n words
        # ... your code here

    # ... your code here

def compare_classifiers(binary_pred, multi_pred, y_test):
    """
    Purpose:
        Compare performance of Binary and Multinomial NB.

    Output:
        1. Classification reports for both models
        2. Analysis of disagreements

    Arguments:
        binary_pred (list): Binary NB predictions
        multi_pred (list): Multinomial NB predictions
        y_test (list): True labels
    """
    # ... your code here

    # Analyze disagreements
    # ... your code here

# Main execution
# ... your code here
    # Load and preprocess IMDB dataset
    # ... your code here

    # Train Binary Naive Bayes
    # ... your code here

    # Make predictions
    # ... your code here

    # Get distinctive words
    # ... your code here

 # Print results
    # ... your code here
```

# Exercise 3: Handling Negation in Sentiment Analysis

## Objective
Improve sentiment classification from Exercise 2 by implementing negation handling.

---

### Tasks:

#### Task 1: Implement Negation Marking
1. **Negation Handling**: Enhance the text preprocessing pipeline to handle negation, as negation can flip the sentiment of specific words.
   - **Negation Terms**: Define a list of common negation terms such as *not*, *no*, *never*, and *cannot*.
   - **Negation Marking**: When a negation term is encountered, mark all following words with a **`NOT_`** prefix until reaching a punctuation mark (e.g., period, comma, exclamation mark).
2. **Custom Test Cases**:
   - Create custom sentences that include negation, both with and without punctuation boundaries.
   - Test the function by verifying if the `NOT_` prefix is applied correctly.

---

### Negation Marking Approach

1. **Identify Negation Terms and Boundaries**:
   - Start by defining negation terms that typically reverse sentiment, like *not*, *no*, *never*, and *cannot*.
   - Treat punctuation marks as boundaries to stop negation influence since they usually signify the end of a sentence or clause.

2. **Apply Negation Prefix**:
   - For each word in a sentence:
     - If a negation term is encountered, begin prefixing the following words with `NOT_` until a punctuation boundary is reached.
   - Example:
     - Original sentence: "I do not like this movie."
     - With negation marking: "I do NOT_like NOT_this NOT_movie."
   
   - This technique allows the model to learn that *NOT_like* might be associated with negative sentiment, distinguishing it from *like*, which would have a positive connotation without negation.

3. **Custom Test Cases**:
   - Test the function with sentences that include negations with and without punctuation.
   - Example custom test cases:
     - "I do not think it is great." should become "I do NOT_think NOT_it NOT_is NOT_great."
     - "This movie is not amazing, but it’s okay." should become "This movie is NOT_amazing, but it’s okay."

---

#### Task 2: Compare Classification Results

1. **Without Negation Handling**:
   - First, apply the sentiment classifier from Exercise 2 without using negation handling to establish a baseline performance.

2. **With Negation Handling**:
   - Implement the modified classifier that includes negation handling during preprocessing.
   - Train and test the classifier again, this time with negation-marked data.

3. **Performance Comparison**:
   - Evaluate both classifiers on accuracy, precision, recall, and F1 score.
   - Analyze differences between the two versions, noting any improvement in sentiment detection.

4. **Error Analysis**:
   - Identify examples that were misclassified without negation handling but corrected with it.
   - Observe cases where negation handling failed or had no impact, and consider potential improvements.

<!-- cell 7 | code -->
```python
"""
IMDB Movie Review Sentiment Analysis with Negation Handling

"""

import re
import csv
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import math
from collections import defaultdict

class NegationHandler:
    """
    Purpose:
        Handle negation in text by marking words following negation terms.

    Approach:
        1. Identify negation terms (e.g., "not", "never", "no")
        2. Mark words following negation until punctuation boundary
        3. Special handling for contractions (e.g., "don't", "isn't")

    Example:
        Input: "This movie is not good, but the acting is amazing"
        Output: "This movie is NOT_good, but the acting is amazing"
    """

    def __init__(self):
        """Initialize negation terms and punctuation boundaries"""
        # ... your code here

    def handle_negation(self, text):
        """
        Purpose:
            Process text and mark words affected by negation.

        Algorithm Steps:
            1. Tokenize text
            2. Identify negation terms
            3. Mark subsequent words until punctuation
            4. Reconstruct text with negation marking

        Arguments:
            text (str): Input text to process

        Returns:
            str: Processed text with negation marking

        Example:
            >>> handler = NegationHandler()
            >>> text = "I do not like this movie at all."
            >>> handler.handle_negation(text)
            "I do NOT_like NOT_this NOT_movie NOT_at NOT_all."
        """
        # ... your code here


def preprocess_with_negation(text, stopwords_dict, negation_handler):
    """
    Purpose:
        Preprocess text with negation handling and return binary word presence.

    Algorithm Steps:
        1. Handle negation marking
        2. Remove HTML tags
        3. Extract words (including negated forms)
        4. Remove stopwords (except negation terms)
        5. Convert to set for binary representation

    Arguments:
        text (str): Raw text input
        stopwords_dict (set): Stopwords to remove
        negation_handler (NegationHandler): Instance for negation processing

    Returns:
        set: Unique processed words including negated forms

    Example:
        >>> text = "This movie is not good, but the acting is great!"
        >>> preprocess_with_negation(text, stopwords, handler)
        {"movie", "NOT_good", "acting", "great"}
    """
    # Step 1: Handle negation
    # ... your code here
    # Step 2: Remove HTML tags
    # ... your code here
    # Step 3: Tokenize words using regex
    # ... your code here
    # Step 4: Remove stopwords (except negation terms)
    # ... your code here


class NegationAwareBinaryNB:
    """
    Binary Naive Bayes classifier with negation awareness.

    Mathematical Foundation:
        Uses modified Bayes' Theorem accounting for negated terms:
        P(c|d) ∝ P(c) * ∏ P(w|c) for w in d

        Where w can be either regular or negated words:
        - P(w|c) for regular words
        - P(NOT_w|c) for negated words

    Key difference:
        - Vocabulary includes both regular and negated forms
        - Separate probability estimates for regular and negated terms
    """

    def __init__(self, alpha=1.0):
        """Initialize classifier with smoothing parameter"""
        # ... your code here

    def fit(self, documents, labels):
        """
        Purpose:
            Train classifier on documents with negation handling.

        Mathematical Steps:
            1. P(c) = docs in class / total docs
            2. For each word w (regular or negated) and class c:
               P(w|c) = (docs with w in c + α) / (docs in c + 2α)

        Arguments:
            documents (list): List of sets containing words (including negated)
            labels (list): Corresponding sentiment labels

        Example:
            >>> docs = [{"great", "NOT_boring"}, {"terrible", "NOT_good"}]
            >>> labels = ["pos", "neg"]
            >>> classifier.fit(docs, labels)
        """
        # ... your code here

        # Count documents per class
        # ... your code here
        # Calculate class priors P(c)
        # ... your code here
        # Build vocabulary and count word presence
        # ... your code here
        # Calculate word probabilities P(w|c) with Laplace smoothing
        # ... your code here

    def predict(self, documents):
        """
        Purpose:
            Predict sentiment using both regular and negated words.

        Mathematical Steps:
            For each doc and class, calculate:
            log(P(c|d)) = log(P(c)) + ∑ log(P(w|c))
            where w includes both regular and negated words

        Arguments:
            documents (list): List of sets containing words

        Returns:
            list: Predicted labels
        """
        # ... your code here

def analyze_negation_impact(classifier, test_docs, test_labels):
    """
    Purpose:
        Analyze the impact of negation handling on classification.

    Analysis Steps:
        1. Identify most common negated terms
        2. Compare predictions with/without negation
        3. Find examples where negation changed the outcome

    Arguments:
        classifier (NegationAwareBinaryNB): Trained classifier
        test_docs (list): Test documents
        test_labels (list): True labels

    Returns:
        dict: Analysis results

    Example:
        >>> results = analyze_negation_impact(classifier, test_docs, test_labels)
        >>> print(results['common_negated'])
        ["NOT_good", "NOT_like", "NOT_bad"]
    """
    # ... your code here

def test_negation_handler():
    """
    Purpose:
        Test negation handling with custom test cases.

    Test Cases:
        1. Simple negation
        2. Multiple negations
        3. Negation with punctuation
        4. Contractions

    Example:
        >>> test_negation_handler()
        Test Case 1: "I do not like this movie"
        Result: "i do NOT_like NOT_this NOT_movie"
        ...
    """
    # ... your code here

# Main execution
# ... your code here
    # Initialize negation handler
    # ... your code here

    # Test negation handling
    # ... your code here

    # Load and preprocess IMDB dataset with negation
    # ... your code here

            # ... your code here

    # ... your code here

    # Train classifier
    # ... your code here

    # Make predictions
    # ... your code here

    # Analyze results
    # ... your code here
```

# Exercise 4: Extend Sentiment Classification with Lexicons

## Objective
Enhance the sentiment classification implemented in Exercise 1 by incorporating features from pre-built sentiment lexicons and evaluate the results.

---

### Tasks:

#### Task 1: Incorporate Lexicon Features
1. **Load a Sentiment Lexicon**:
   - Use the lexicon file provided with this notebook which contain pre-defined lists of positive and negative words commonly associated with sentiment.
   
2. **Create Lexicon Features**:
   - For each text sample, calculate feature counts based on words that match entries in the lexicon.
   - Features to calculate:
     - **Positive Count**: Count the number of positive words in the text (words found in the positive category of the lexicon).
     - **Negative Count**: Count the number of negative words in the text (words found in the negative category of the lexicon).
   - These counts will act as additional features for the classifier, representing overall positive and negative sentiment expressed in the text.

3. **Combine Lexicon Features with Existing Features**:
   - Use the **bag-of-words** (BoW) representation developed in Exercise 1 for word-based features.
   - Combine the BoW features with the lexicon-based features (positive and negative counts) to build a comprehensive feature set.

---

#### Task 2: Evaluate the Impact of Lexicon Features
1. **Baseline Evaluation**:
   - Train and evaluate the original Multinomial Naïve Bayes classifier using only the BoW features from Exercise 1.
   - Record the accuracy, precision, recall, and F1 score.

2. **Lexicon Features Evaluation**:
   - Train and evaluate a new classifier using only the lexicon features (positive and negative counts).
   - Assess the performance to understand the effectiveness of the lexicon as a sentiment analysis tool.

3. **Combined Features Evaluation**:
   - Train and evaluate a classifier using the combined features from the BoW and the lexicon counts.
   - Analyze whether the integration of lexicon features improves sentiment classification performance.

4. **Performance Comparison**:
   - Calculate accuracy, precision, recall, and F1 score for each approach (BoW only, lexicon only, and combined).
   - Discuss the results to see if lexicon features enhance classification performance, particularly in scenarios where word-based features alone may fall short.

---

### Summary and Analysis

- **Analysis of Results**:
  - Observe the impact of lexicon features on the performance of the sentiment classification model.
  - Identify instances where lexicon features improve or degrade classification accuracy compared to using only word-based features.
  - Reflect on why combining features might yield better sentiment classification results by integrating sentiment-specific knowledge from the lexicons.

<!-- cell 9 | code -->
```python
"""
Exercise 4: Sentiment Classification with Lexicons
Fixed version with all required imports and functions
"""

import re
import csv
import math
from collections import Counter
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# ===== Functions from Exercise 1 =====

def preprocess_text(text, stopwords_dict, remove_stopwords=True, stem=False, lemmatize=False):
    """Preprocess text for classification"""
    # ... your code here

def load_imdb_data(file_path):
    """Load and preprocess IMDB dataset"""
    # ... your code here

class SimpleNaiveBayes:
    """Multinomial Naive Bayes classifier"""
    
    def __init__(self):
        # ... your code here
    
    def fit(self, documents, labels):
        """Train the classifier"""
        # ... your code here
        
        # Count documents per class
        # ... your code here
        
        # Calculate priors
        # ... your code here
        
        # Build vocabulary
        # ... your code here
        
        # Initialize counters
        # ... your code here
        
        # Count words
        # ... your code here
        
        # Calculate probabilities
        # ... your code here
    
    def predict(self, documents):
        """Predict labels for documents"""
        # ... your code here
            
            # ... your code here
                
                # ... your code here
            
            # ... your code here
        
        # ... your code here

# ===== Exercise 4 Functions =====

def load_lexicon(file_path):
    """
    Load a sentiment lexicon from a file.
    
    Arguments:
        file_path (str): Path to lexicon CSV file
    
    Returns:
        dict: Dictionary with 'positive' and 'negative' word sets
    """
    # ... your code here

def create_lexicon_features(text, lexicon):
    """
    Calculate sentiment ratios based on lexicon.
    
    Arguments:
        text (str): Review text
        lexicon (dict): Sentiment lexicon
    
    Returns:
        dict: Positive and negative word ratios
    """
    # ... your code here

def combine_features(bow_features, lexicon_features):
    """
    Combine BoW and lexicon features.
    
    Arguments:
        bow_features (list): List of words (BoW)
        lexicon_features (dict): Lexicon-based features
    
    Returns:
        dict: Combined feature dictionary
    """
    # Convert list to Counter (word frequencies)
    # ... your code here
    
    # Add lexicon features
    # ... your code here

def evaluate_classifier(X_train, y_train, X_test, y_test, feature_type="BoW"):
    """
    Train and evaluate classifier on specified features.
    
    Arguments:
        X_train, X_test: Training and test features
        y_train, y_test: Training and test labels
        feature_type (str): Feature type description
    """
    # ... your code here

# ===== Main Execution =====

# ... your code here
    
    # ... your code here
```