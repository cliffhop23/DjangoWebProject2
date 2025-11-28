from django.shortcuts import render
from django.http import HttpRequest
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pandas as pd

# Sample data for training the model (in a real app, this would be a large dataset)
data = {
    'url': [
        'google.com', 'youtube.com', 'facebook.com', 'wikipedia.org', # Safe
        'login-secure-aol.com', 'update-your-paypal-account.com', 'apple-support-security.net', 'verify-chase-bank.org' # Phishing
    ],
    'label': [0, 0, 0, 0, 1, 1, 1, 1]  # 0 for safe, 1 for phishing
}
df = pd.DataFrame(data)

# Create feature extractor and train the model
vectorizer = TfidfVectorizer()
X_train = vectorizer.fit_transform(df['url'])
y_train = df['label']
model = LogisticRegression()
model.fit(X_train, y_train)

def phishing_detector(request):
    """Renders the phishing detector page and handles URL analysis."""
    result = None
    if request.method == 'POST':
        url = request.POST.get('url')
        if url:
            # Use the trained model to make a prediction
            X_predict = vectorizer.transform([url])
            prediction = model.predict(X_predict)
            if prediction[0] == 1:
                result = "Warning: This URL might be a phishing attempt."
            else:
                result = "This URL appears to be safe."
    return render(
        request,
        'cybersecurity_agent/phishing_detector.html',
        {
            'title': 'Phishing Detector',
            'result': result,
        }
    )
