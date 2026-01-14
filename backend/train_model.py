import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score
import joblib

# Download dataset
import urllib.request
url = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"
filename = "sms.tsv"
urllib.request.urlretrieve(url, filename)

# Load dataset
df = pd.read_csv(filename, sep='\t', header=None, names=['label', 'message'])


# Add custom spam example to improve detection
custom_spam = pd.DataFrame({
    'label': ['spam'],
    'message': ["Congrats! You’ve been selected to win a $1,000 gift card."]
})
df = pd.concat([df, custom_spam], ignore_index=True)

# Encode labels
df['label_num'] = df.label.map({'ham': 0, 'spam': 1})

# Split data
X_train, X_test, y_train, y_test = train_test_split(df['message'], df['label_num'], test_size=0.2, random_state=42)

# Build pipeline
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer()),
    ('clf', MultinomialNB()),
])

# Train
pipeline.fit(X_train, y_train)

# Evaluate
preds = pipeline.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"Test accuracy: {acc:.3f}")

# Save model
joblib.dump(pipeline, 'spam_model.joblib')
