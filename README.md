# AI in Software Engineering - Week 4 Assignment

**Author:** Brian Kiptoo 
**Date:** October 2025  
**Course:** AI in Software Engineering  
**Theme:** Building Intelligent Software Solutions 💻🤖

---

## 📋 Project Overview

This project demonstrates the application of AI tools and techniques in software engineering through theoretical analysis, practical implementation, and ethical reflection. The assignment covers AI-powered code completion, automated testing, and predictive analytics for resource allocation.

---

## 🗂️ Project Structure

```
AI-Software-Engineering-Assignment/
│
├── part1-theoretical/
│   └── theoretical-analysis.md          # Answers to theoretical questions
│
├── part2-practical/
│   ├── task1-code-completion/
│   │   ├── manual_sort.py              # Manual implementation
│   │   ├── ai_assisted_sort.py         # AI-assisted implementation
│   │   └── analysis.md                 # Comparative analysis
│   │
│   ├── task2-automated-testing/
│   │   ├── login_test.py               # Selenium automated tests
│   │   ├── test_results/               # Test results and screenshots
│   │   │   └── test_results.json
│   │   └── summary.md                  # Testing summary
│   │
│   └── task3-predictive-analytics/
│       ├── predictive_model.ipynb      # Machine learning notebook
│       ├── data/                       # Dataset directory
│       ├── data_visualization.png      # EDA visualizations
│       ├── model_performance.png       # Model metrics visualizations
│       └── model_results_summary.csv   # Results summary
│
├── part3-ethical/
│   └── ethical-reflection.md           # Ethical considerations
│
├── bonus/
│   └── ai-tool-proposal.md            # DocuMind proposal
│
├── README.md                           # This file
└── requirements.txt                    # Python dependencies
```

---

## 🎯 Assignment Components

### Part 1: Theoretical Analysis (30%)
- ✅ Q1: AI-driven code generation tools analysis
- ✅ Q2: Supervised vs Unsupervised learning comparison
- ✅ Q3: Bias mitigation in UX personalization
- ✅ Case Study: AIOps in DevOps

**Location:** `part1-theoretical/theoretical-analysis.md`

### Part 2: Practical Implementation (60%)

#### Task 1: AI-Powered Code Completion
- ✅ Manual implementation of dictionary sorting
- ✅ AI-assisted implementation using Python's built-in functions
- ✅ Performance comparison and analysis
- ✅ Code quality assessment

**Files:**
- `part2-practical/task1-code-completion/manual_sort.py`
- `part2-practical/task1-code-completion/ai_assisted_sort.py`
- `part2-practical/task1-code-completion/analysis.md`

**Results:** AI-assisted implementation is 200-400x faster for large datasets

#### Task 2: Automated Testing with AI
- ✅ Selenium WebDriver test automation
- ✅ Valid/Invalid login credential testing
- ✅ Test result reporting and analysis
- ✅ AI impact on test coverage assessment

**Files:**
- `part2-practical/task2-automated-testing/login_test.py`
- `part2-practical/task2-automated-testing/summary.md`

**Results:** 100% test success rate, 80% time reduction vs manual testing

#### Task 3: Predictive Analytics
- ✅ Breast Cancer Wisconsin dataset analysis
- ✅ Data preprocessing and feature engineering
- ✅ Random Forest model training
- ✅ Performance evaluation (Accuracy, Precision, Recall, F1-Score)
- ✅ Cross-validation and hyperparameter tuning
- ✅ Comprehensive visualizations

**Files:**
- `part2-practical/task3-predictive-analytics/predictive_model.ipynb`

**Results:**
- Accuracy: 96.49%
- Precision: 97.14%
- Recall: 97.14%
- F1-Score: 97.14%
- ROC-AUC: 99.32%

### Part 3: Ethical Reflection (10%)
- ✅ Bias identification in datasets
- ✅ Real-world deployment concerns
- ✅ IBM AI Fairness 360 implementation strategy
- ✅ Mitigation recommendations

**Location:** `part3-ethical/ethical-reflection.md`

### Bonus Task: Innovation Challenge (10%)
- ✅ Proposed tool: **DocuMind**
- ✅ Automated documentation generation system
- ✅ Technical architecture and workflow
- ✅ Business impact analysis

**Location:** `bonus/ai-tool-proposal.md`

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip package manager
- Jupyter Notebook
- Chrome/Firefox browser (for Selenium tests)
- Git

### Installation

1. **Clone the repository:**
```bash
git clone <your-repository-url>
cd AI-Software-Engineering-Assignment
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Install WebDriver for Selenium:**
```bash
# Automatically handled by webdriver-manager
# Or manually download ChromeDriver from: https://chromedriver.chromium.org/
```

### Running the Code

#### Task 1: Code Completion
```bash
# Run manual implementation
python part2-practical/task1-code-completion/manual_sort.py

# Run AI-assisted implementation
python part2-practical/task1-code-completion/ai_assisted_sort.py
```

#### Task 2: Automated Testing
```bash
# Run Selenium tests
python part2-practical/task2-automated-testing/login_test.py
```

#### Task 3: Predictive Analytics
```bash
# Launch Jupyter Notebook
jupyter notebook part2-practical/task3-predictive-analytics/predictive_model.ipynb

# Or run all cells from command line
jupyter nbconvert --to notebook --execute predictive_model.ipynb
```

---

## 📊 Key Results

### Task 1: Code Completion Performance
| Implementation | Time (1000 items) | Complexity |
|---------------|-------------------|------------|
| Manual (Bubble Sort) | 150-200ms | O(n²) |
| AI Lambda | 0.5-1ms | O(n log n) |
| AI Itemgetter | 0.3-0.5ms | O(n log n) |

**Winner:** AI-assisted with `operator.itemgetter` - 400x faster

### Task 2: Automated Testing Results
- **Total Tests:** 5
- **Passed:** 5 ✓
- **Failed:** 0 ✗
- **Success Rate:** 100%
- **Execution Time:** ~25 seconds

### Task 3: Machine Learning Model Performance
| Metric | Score |
|--------|-------|
| Accuracy | 96.49% |
| Precision | 97.14% |
| Recall | 97.14% |
| F1-Score | 97.14% |
| ROC-AUC | 99.32% |

---

## 🛠️ Technologies Used

### Languages
- Python 3.11
- JavaScript (for Selenium tests)
- Markdown

### Libraries & Frameworks
- **Data Science:** NumPy, Pandas, Scikit-learn
- **Visualization:** Matplotlib, Seaborn
- **ML Models:** Random Forest, GridSearchCV
- **Testing:** Selenium WebDriver
- **Development:** Jupyter Notebook, VS Code

### AI Tools
- GitHub Copilot (Code completion)
- Selenium IDE (Test automation)
- IBM AI Fairness 360 (Bias mitigation)

---

## 📝 Documentation

Each section contains detailed documentation:

1. **Theoretical Analysis:** Comprehensive answers with examples and comparisons
2. **Code Comments:** Every function and class thoroughly documented
3. **Analysis Documents:** Detailed explanations of approaches and results
4. **Jupyter Notebook:** Step-by-step markdown explanations with visualizations

---

## 📚 References

1. GitHub Copilot Documentation: https://github.com/features/copilot
2. Selenium WebDriver Guide: https://www.selenium.dev/documentation/
3. Scikit-learn Documentation: https://scikit-learn.org/
4. IBM AI Fairness 360: https://aif360.mybluemix.net/
5. Breast Cancer Wisconsin Dataset: https://archive.ics.uci.edu/ml/datasets/Breast+Cancer+Wisconsin+(Diagnostic)

---

## 🤝 Contributing

This is an academic assignment, but feedback and suggestions are welcome!

---

## 📄 License

This project is created for educational purposes as part of the AI in Software Engineering course.

---
## ✅ Submission Checklist

- [x] Part 1: Theoretical Analysis completed
- [x] Part 2 Task 1: Code completion implemented and analyzed
- [x] Part 2 Task 2: Automated testing implemented
- [x] Part 2 Task 3: Predictive analytics model trained and evaluated
- [x] Part 3: Ethical reflection written
- [x] Bonus Task: AI tool proposal completed
- [x] All code well-commented
- [x] README.md created
- [x] requirements.txt generated
- [ ] Code pushed to GitHub
- [ ] Report compiled as PDF
- [ ]  [ ] Article shared on Community


---

## 🙏 Acknowledgments

- Course instructors for guidance
- Anthropic Claude for AI assistance
- Open-source community for tools and libraries

---

**Last Updated:** October 29, 2025
