import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# 1. Data Load
df = pd.read_csv("data/netflix_titles.csv")

# 2. Data Preprocessing (Cleaning)
# Hum 'description' se 'type' predict karenge
df = df[['description', 'type']].dropna()

# 3. Feature Selection
X = df['description'] # Input
y = df['type']        # Output (Target)

# 4. Text ko Numbers mein convert karna (Vectorization)
tfidf = TfidfVectorizer(max_features=1000, stop_words='english')
X_vectorized = tfidf.fit_transform(X)

# 5. Train-Test Split (80% Training, 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(X_vectorized, y, test_size=0.2, random_state=42)

# 6. Model Training (Random Forest)
model = RandomForestClassifier()
model.fit(X_train, y_train)

# 7. Model Evaluation
y_pred = model.predict(X_test)

print("\n--- Task 2: Machine Learning Results ---")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.2f}")
print("\nClassification Report:\n", classification_report(y_test, y_pred))