from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

def predict_campaign_response(data):
    """
    Train a Random Forest Classifier to predict campaign response.
    """
    # Features and target
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    y = data['Response']  # Target: Response to campaigns

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train model
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    # Predict and evaluate
    predictions = model.predict(X_test)
    report = classification_report(y_test, predictions, output_dict=True)

    return {"classification_report": report, "predictions": predictions.tolist()}
