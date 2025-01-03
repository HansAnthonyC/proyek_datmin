from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

def random_forest_classifier(data):
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    y = data['Response']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    report = classification_report(y_test, predictions, output_dict=True)

    return {"classification_report": report, "predictions": predictions.tolist()}

def knn_classifier(data):
    X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
    y = data['Response']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    knn = KNeighborsClassifier(n_neighbors=5)
    knn.fit(X_train, y_train)

    predictions = knn.predict(X_test)
    report = classification_report(y_test, predictions, output_dict=True)

    return {"classification_report": report, "predictions": predictions.tolist()}

def recommend_target_market(data):
    """
    Recommend customers who are most likely to respond to campaigns.
    """
    recommended_customers = data[data['Response'] == 1]
    return recommended_customers[['ID', 'Income', 'MntWines', 'MntFruits']]
