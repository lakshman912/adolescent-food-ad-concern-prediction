
### Machine Learning Models
- **Decision Tree**
- **Random Forest**
- **K-Nearest Neighbors (KNN)**
- **Support Vector Machines (SVM)**
- **AdaBoost**
- **XGBoost**
- **Stacking Ensemble** (Best Performance)

### Model Architecture
```
Stacking Ensemble:
├── Base Learners:
│   ├── Random Forest
│   ├── K-Nearest Neighbors
│   └── Support Vector Machines
└── Meta-learner: Logistic Regression
```

### Performance Metrics
| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| **Stacking Ensemble** | **98.54%** | **0.99** | **0.99** | **0.99** |
| Random Forest | 98.50% | 0.99 | 0.98 | 0.98 |
| XGBoost | 98.50% | 0.99 | 0.98 | 0.98 |
| SVM | 98.50% | 0.99 | 0.98 | 0.98 |


Python 3.8+


pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=1.0.0
xgboost>=1.5.0
lime>=0.2.0
matplotlib>=3.4.0
seaborn>=0.11.0
plotly>=5.0.0
imbalanced-learn>=0.8.0

