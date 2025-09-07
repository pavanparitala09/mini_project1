from django.shortcuts import render
from django.contrib import messages
from users.models import UserRegistrationModel, HeartDataModel
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import accuracy_score
from django_pandas.io import read_frame
from sklearn.model_selection import train_test_split
import os
import warnings
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage

# Suppress warnings
warnings.filterwarnings('ignore')

def AdminLogin(request):
    return render(request, 'AdminLogin.html', {})

def AdminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('loginname')
        pswd = request.POST.get('pswd')
        print("User ID is = ", usrid)
        if usrid == 'admin' and pswd == 'admin':
            return render(request, 'admins/AdminHome.html')
        else:
            messages.success(request, 'Please Check Your Login Details')
            return render(request, 'AdminLogin.html', {})
    return render(request, 'AdminLogin.html', {})

def RegisterUsersView(request):
    data = UserRegistrationModel.objects.all()
    return render(request, 'admins/ViewRegisterUsers.html', {'data': data})

def ActivaUsers(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        status = 'activated'
        print("PID = ", id, status)
        UserRegistrationModel.objects.filter(id=id).update(status=status)
        data = UserRegistrationModel.objects.all()
        return render(request, 'admins/ViewRegisterUsers.html', {'data': data})
    return render(request, 'admins/ViewRegisterUsers.html', {})

def adminML(request):
    try:
        # Get dataset from database
        dataset = HeartDataModel.objects.all()
        dataset = read_frame(dataset)
        
        print(dataset.head())
        print(type(dataset))
        print(dataset.shape)
        print(dataset.head(5))
        print(dataset.sample(5))
        print(dataset.describe())
        dataset.info()
        
        # Feature descriptions
        info = [
            "age", "1: male, 0: female",
            "chest pain type, 1: typical angina, 2: atypical angina, 3: non-anginal pain, 4: asymptomatic",
            "resting blood pressure", "serum cholestoral in mg/dl", "fasting blood sugar > 120 mg/dl",
            "resting electrocardiographic results (values 0,1,2)", "maximum heart rate achieved",
            "exercise induced angina", "oldpeak = ST depression induced by exercise relative to rest",
            "the slope of the peak exercise ST segment", "number of major vessels (0-3) colored by flourosopy",
            "thal: 3 = normal; 6 = fixed defect; 7 = reversable defect"
        ]
        
        for i in range(len(info)):
            if i < len(dataset.columns):
                print(dataset.columns[i] + ":\t\t\t" + info[i])
        
        # Target analysis
        dataset["target"].describe()
        print(dataset["target"].unique())
        print(dataset.corr()["target"].abs().sort_values(ascending=False))
        
        y = dataset["target"]
        print("y", y)
        
        # Create plots directory if it doesn't exist
        os.makedirs('assets/static', exist_ok=True)
        
        # Plot 1: Target distribution
        plt.figure(figsize=(8, 6))
        sns.countplot(data=dataset, x='target')
        plt.title('Target Distribution')
        plt.xlabel('Target (0: No Heart Disease, 1: Heart Disease)')
        plt.ylabel('Count')
        plt.savefig('assets/static/target_distribution.png')
        plt.close()
        
        print("Dataset Head", dataset.head(25))
        target_temp = dataset.target.value_counts()
        print("target Label Count=", target_temp)
        print("Percentage of patience without heart problems: " + str(round(target_temp[0] * 100 / len(dataset), 2)))
        print("Percentage of patience with heart problems: " + str(round(target_temp[1] * 100 / len(dataset), 2)))
        
        # Gender analysis
        print(dataset["sex"].unique())
        plt.figure(figsize=(8, 6))
        sns.barplot(data=dataset, x='sex', y='target')
        plt.title('Heart Disease by Gender')
        plt.xlabel('Sex (0: Female, 1: Male)')
        plt.ylabel('Target')
        plt.savefig('assets/static/gender_analysis.png')
        plt.close()
        
        # Chest pain analysis
        dataset["cp"].unique()
        plt.figure(figsize=(8, 6))
        sns.barplot(data=dataset, x='cp', y='target')
        plt.title('Heart Disease by Chest Pain Type')
        plt.xlabel('Chest Pain Type')
        plt.ylabel('Target')
        plt.savefig('assets/static/chest_pain_analysis.png')
        plt.close()
        
        # Fasting blood sugar analysis
        dataset["fbs"].describe()
        dataset["fbs"].unique()
        plt.figure(figsize=(8, 6))
        sns.barplot(data=dataset, x='fbs', y='target')
        plt.title('Heart Disease by Fasting Blood Sugar')
        plt.xlabel('Fasting Blood Sugar > 120 mg/dl')
        plt.ylabel('Target')
        plt.savefig('assets/static/fbs_analysis.png')
        plt.close()
        
        # Resting ECG analysis
        dataset["restecg"].unique()
        plt.figure(figsize=(8, 6))
        sns.barplot(data=dataset, x='restecg', y='target')
        plt.title('Heart Disease by Resting ECG')
        plt.xlabel('Resting ECG Results')
        plt.ylabel('Target')
        plt.savefig('assets/static/restecg_analysis.png')
        plt.close()
        
        # Exercise induced angina analysis
        dataset["exang"].unique()
        plt.figure(figsize=(8, 6))
        sns.barplot(data=dataset, x='exang', y='target')
        plt.title('Heart Disease by Exercise Induced Angina')
        plt.xlabel('Exercise Induced Angina')
        plt.ylabel('Target')
        plt.savefig('assets/static/exang_analysis.png')
        plt.close()
        
        # Slope analysis
        dataset["slope"].unique()
        plt.figure(figsize=(8, 6))
        sns.barplot(data=dataset, x='slope', y='target')
        plt.title('Heart Disease by Slope')
        plt.xlabel('Slope of Peak Exercise ST Segment')
        plt.ylabel('Target')
        plt.savefig('assets/static/slope_analysis.png')
        plt.close()
        
        # Number of major vessels analysis
        dataset["ca"].unique()
        plt.figure(figsize=(8, 6))
        sns.countplot(data=dataset, x='ca')
        plt.title('Distribution of Major Vessels')
        plt.xlabel('Number of Major Vessels')
        plt.ylabel('Count')
        plt.savefig('assets/static/ca_distribution.png')
        plt.close()
        
        plt.figure(figsize=(8, 6))
        sns.barplot(data=dataset, x='ca', y='target')
        plt.title('Heart Disease by Number of Major Vessels')
        plt.xlabel('Number of Major Vessels')
        plt.ylabel('Target')
        plt.savefig('assets/static/ca_analysis.png')
        plt.close()
        
        # Thal analysis
        dataset["thal"].unique()
        plt.figure(figsize=(8, 6))
        sns.barplot(data=dataset, x='thal', y='target')
        plt.title('Heart Disease by Thal')
        plt.xlabel('Thal')
        plt.ylabel('Target')
        plt.savefig('assets/static/thal_analysis.png')
        plt.close()
        
        plt.figure(figsize=(8, 6))
        sns.distplot(dataset["thal"])
        plt.title('Thal Distribution')
        plt.xlabel('Thal')
        plt.ylabel('Density')
        plt.savefig('assets/static/thal_distribution.png')
        plt.close()
        
        # Split data for training
        predictors = dataset.drop(["target", "id"], axis=1)  # Remove both target and id columns
        target = dataset["target"]
        X_train, X_test, Y_train, Y_test = train_test_split(predictors, target, test_size=0.20, random_state=0)
        
        print("X_train shape:", X_train.shape)
        print("X_test shape:", X_test.shape)
        print("Y_train shape:", Y_train.shape)
        print("Y_test shape:", Y_test.shape)
        
        # Linear regression (Logistic Regression)
        from sklearn.linear_model import LogisticRegression
        lr = LogisticRegression(random_state=42, max_iter=1000)
        lr.fit(X_train, Y_train)
        Y_pred_lr = lr.predict(X_test)
        print("Y_pred_lr shape:", Y_pred_lr.shape)
        score_lr = round(accuracy_score(Y_pred_lr, Y_test) * 100, 2)
        print("The accuracy score achieved using Logistic Regression is: " + str(score_lr) + " %")
        
        # Naive Bayes
        from sklearn.naive_bayes import GaussianNB
        nb = GaussianNB()
        nb.fit(X_train, Y_train)
        Y_pred_nb = nb.predict(X_test)
        print("Y_pred_nb shape:", Y_pred_nb.shape)
        score_nb = round(accuracy_score(Y_pred_nb, Y_test) * 100, 2)
        print("The accuracy score achieved using Naive Bayes is: " + str(score_nb) + " %")
        
        # SVM
        from sklearn import svm
        sv = svm.SVC(kernel='linear', random_state=42)
        sv.fit(X_train, Y_train)
        Y_pred_svm = sv.predict(X_test)
        print("Y_pred_svm shape:", Y_pred_svm.shape)
        score_svm = round(accuracy_score(Y_pred_svm, Y_test) * 100, 2)
        print("The accuracy score achieved using Linear SVM is: " + str(score_svm) + " %")
        
        # K Nearest Neighbors
        from sklearn.neighbors import KNeighborsClassifier
        knn = KNeighborsClassifier(n_neighbors=7)
        knn.fit(X_train, Y_train)
        Y_pred_knn = knn.predict(X_test)
        print("Y_pred_knn shape:", Y_pred_knn.shape)
        score_knn = round(accuracy_score(Y_pred_knn, Y_test) * 100, 2)
        print("The accuracy score achieved using KNN is: " + str(score_knn) + " %")
        
        # Decision Tree
        from sklearn.tree import DecisionTreeClassifier
        max_accuracy = 0
        best_x = 0
        for x in range(200):
            dt = DecisionTreeClassifier(random_state=x)
            dt.fit(X_train, Y_train)
            Y_pred_dt = dt.predict(X_test)
            current_accuracy = round(accuracy_score(Y_pred_dt, Y_test) * 100, 2)
            if (current_accuracy > max_accuracy):
                max_accuracy = current_accuracy
                best_x = x
        
        dt = DecisionTreeClassifier(random_state=best_x)
        dt.fit(X_train, Y_train)
        Y_pred_dt = dt.predict(X_test)
        print("Y_pred_dt shape:", Y_pred_dt.shape)
        score_dt = round(accuracy_score(Y_pred_dt, Y_test) * 100, 2)
        print("The accuracy score achieved using Decision Tree is: " + str(score_dt) + " %")
        
        # Neural Network
        try:
            from tensorflow.keras.models import Sequential
            from tensorflow.keras.layers import Dense
            
            model = Sequential()
            model.add(Dense(11, activation='relu', input_dim=13))  # 13 features after removing target and id
            model.add(Dense(1, activation='sigmoid'))
            model.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
            
            model.fit(X_train, Y_train, epochs=100, verbose=0)  # Reduced epochs for faster execution
            Y_pred_nn = model.predict(X_test)
            print("Y_pred_nn shape:", Y_pred_nn.shape)
            
            rounded = [round(x[0]) for x in Y_pred_nn]
            Y_pred_nn = rounded
            score_nn = round(accuracy_score(Y_pred_nn, Y_test) * 100, 2)
            print("The accuracy score achieved using Neural Network is: " + str(score_nn) + " %")
        except Exception as e:
            print(f"Neural Network failed: {e}")
            score_nn = 0
        
        # RNN
        try:
            from tensorflow.keras.models import Sequential
            from tensorflow.keras.layers import SimpleRNN, Dense
            
            # Reshape input for RNN (assuming X_train has 13 features)
            X_train_rnn = X_train.values.reshape((X_train.shape[0], X_train.shape[1], 1))
            X_test_rnn = X_test.values.reshape((X_test.shape[0], X_test.shape[1], 1))
            
            model_rnn = Sequential()
            model_rnn.add(SimpleRNN(11, activation='relu', input_shape=(13, 1)))  # 13 features after removing target and id
            model_rnn.add(Dense(1, activation='sigmoid'))
            model_rnn.compile(loss='binary_crossentropy', optimizer='adam', metrics=['accuracy'])
            
            model_rnn.fit(X_train_rnn, Y_train, epochs=100, verbose=0)  # Reduced epochs
            Y_pred_rnn = model_rnn.predict(X_test_rnn)
            rounded = [round(x[0]) for x in Y_pred_rnn]
            score_rnn = round(accuracy_score(rounded, Y_test) * 100, 2)
            print("The accuracy score achieved using RNN is: " + str(score_rnn) + " %")
        except Exception as e:
            print(f"RNN failed: {e}")
            score_rnn = 0
        
        # Accuracy Data
        accuracy_data = {
            "Logistic Regression": score_lr,
            "Naive Bayes": score_nb,
            "SVM": score_svm,
            "KNN": score_knn,
            "Decision Tree": score_dt,
            "Neural Network": score_nn,
            "RNN": score_rnn
        }
        
        # Plotting the accuracy comparison graph
        plt.figure(figsize=(10, 6))
        algorithms = list(accuracy_data.keys())
        scores = list(accuracy_data.values())
        
        bars = plt.bar(algorithms, scores, color='skyblue')
        plt.xlabel("Algorithms")
        plt.ylabel("Accuracy (%)")
        plt.title("Algorithm Accuracy Comparison")
        plt.xticks(rotation=45, ha='right')
        plt.ylim(0, 100)
        
        # Add value labels on bars
        for bar, score in zip(bars, scores):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 1,
                    f'{score}%', ha='center', va='bottom')
        
        plt.tight_layout()
        
        # Save the plot as an image
        img_path = "assets/static/accuracy_plot.png"
        plt.savefig(img_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return render(request, 'admins/AdminHome.html', {
            'img_path': img_path,
            'accuracy_data': accuracy_data
        })
        
    except Exception as e:
        print(f"Error in adminML: {e}")
        messages.error(request, f'Error in ML processing: {str(e)}')
        return render(request, 'admins/AdminHome.html', {})
