# Heart Stroke Risk Prediction with Hybrid Deep Transfer Learning Framework

A Django-based web application that uses multiple machine learning algorithms to predict heart stroke risk based on various medical parameters.

## Features

- **Multiple ML Algorithms**: Logistic Regression, Naive Bayes, SVM, KNN, Decision Tree, Neural Network, and RNN
- **Data Visualization**: Comprehensive charts and graphs for data analysis
- **User Management**: Admin panel for user registration and management
- **Real-time Analysis**: Run ML analysis and compare algorithm performance
- **Modern UI**: Responsive and beautiful user interface

## Technologies Used

- **Backend**: Django 4.2.7
- **Database**: SQLite
- **Machine Learning**: Scikit-learn, TensorFlow, Keras
- **Data Visualization**: Matplotlib, Seaborn
- **Frontend**: HTML5, CSS3, JavaScript

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd miniProject
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### Step 6: Load Sample Data

```bash
python manage.py load_heart_data
```

### Step 7: Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage

### Admin Login

- **URL**: `http://127.0.0.1:8000/`
- **Default Credentials**: 
  - Username: `admin`
  - Password: `admin`

### Features

1. **Admin Dashboard**: View system overview and navigation
2. **ML Analysis**: Run machine learning algorithms and compare performance
3. **User Management**: View and manage registered users
4. **Data Visualization**: View various charts and analysis plots

### Running ML Analysis

1. Login as admin
2. Click "Run ML Analysis" button
3. Wait for the analysis to complete
4. View results and accuracy comparison charts

## Project Structure

```
miniProject/
├── heart_stroke_prediction/     # Main Django project
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── users/                       # Users app
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── management/
│       └── commands/
│           └── load_heart_data.py
├── templates/                   # HTML templates
│   ├── AdminLogin.html
│   └── admins/
│       ├── AdminHome.html
│       └── ViewRegisterUsers.html
├── assets/                      # Generated plots and static files
├── manage.py
├── requirements.txt
└── README.md
```

## Machine Learning Algorithms

The system implements the following algorithms:

1. **Logistic Regression**: Linear classification algorithm
2. **Naive Bayes**: Probabilistic classifier
3. **Support Vector Machine (SVM)**: Linear kernel classifier
4. **K-Nearest Neighbors (KNN)**: Instance-based learning
5. **Decision Tree**: Tree-based classifier with optimization
6. **Neural Network**: Multi-layer perceptron
7. **Recurrent Neural Network (RNN)**: Sequential data processing

## Data Features

The heart disease dataset includes the following features:

- **age**: Age in years
- **sex**: Gender (1: male, 0: female)
- **cp**: Chest pain type (1-4)
- **trestbps**: Resting blood pressure
- **chol**: Serum cholesterol
- **fbs**: Fasting blood sugar
- **restecg**: Resting ECG results
- **thalach**: Maximum heart rate achieved
- **exang**: Exercise induced angina
- **oldpeak**: ST depression induced by exercise
- **slope**: Slope of peak exercise ST segment
- **ca**: Number of major vessels
- **thal**: Thalassemia
- **target**: Heart disease presence (0: no, 1: yes)

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed correctly
2. **Database Errors**: Run migrations and check database configuration
3. **ML Model Errors**: Ensure sufficient data is loaded using `load_heart_data` command
4. **Plot Generation Errors**: Check if `assets/static` directory exists and is writable

### Performance Optimization

- Reduce epochs in neural network training for faster execution
- Use smaller datasets for development/testing
- Implement caching for ML results

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please open an issue in the repository.

## Acknowledgments

- UCI Machine Learning Repository for the heart disease dataset
- Django community for the excellent web framework
- Scikit-learn and TensorFlow teams for ML libraries


