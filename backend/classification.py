from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from sklearn.metrics import accuracy_score, classification_report

from sklearn.metrics import accuracy_score, classification_report


def random_forest_classifier(data):
   # Fitur yang relevan untuk klasifikasi
   X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
   y = data['Response']  # Target untuk klasifikasi

   # Fitur yang relevan untuk klasifikasi
   X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
   y = data['Response']  # Target untuk klasifikasi


   # Splitting dataset into training and testing sets
   X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
   # Splitting dataset into training and testing sets
   X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)


   # Inisialisasi model Random Forest
   model = RandomForestClassifier(n_estimators=100, random_state=42)
   model.fit(X_train, y_train)

   # Inisialisasi model Random Forest
   model = RandomForestClassifier(n_estimators=100, random_state=42)
   model.fit(X_train, y_train)


   # Evaluasi model
   y_pred = model.predict(X_test)
   accuracy = accuracy_score(y_test, y_pred)
   report = classification_report(y_test, y_pred, output_dict=True)


   # Evaluasi model
   y_pred = model.predict(X_test)
   accuracy = accuracy_score(y_test, y_pred)
   report = classification_report(y_test, y_pred, output_dict=True)


   # Fitur paling penting
   feature_importances = model.feature_importances_


   return {
       "accuracy": accuracy,
       "classification_report": report,
       "feature_importances": dict(zip(X.columns, feature_importances))
   }

   # Fitur paling penting
   feature_importances = model.feature_importances_


   return {
       "accuracy": accuracy,
       "classification_report": report,
       "feature_importances": dict(zip(X.columns, feature_importances))
   }


def knn_classifier(data):
   X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
   y = data['Response']

   X = data[['Income', 'MntWines', 'MntFruits', 'MntMeatProducts', 'Days_Customer']]
   y = data['Response']


   X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

   X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


   knn = KNeighborsClassifier(n_neighbors=5)
   knn.fit(X_train, y_train)

   knn = KNeighborsClassifier(n_neighbors=5)
   knn.fit(X_train, y_train)


   predictions = knn.predict(X_test)
   report = classification_report(y_test, predictions, output_dict=True)

   predictions = knn.predict(X_test)
   report = classification_report(y_test, predictions, output_dict=True)


   return {"classification_report": report, "predictions": predictions.tolist()}
   return {"classification_report": report, "predictions": predictions.tolist()}



def recommend_target_market(data):
   """
   Recommend customers who are most likely to respond to campaigns.
   """
   recommended_customers = data[data['Response'] == 1]
   return recommended_customers[['ID', 'Income', 'MntWines', 'MntFruits']]

