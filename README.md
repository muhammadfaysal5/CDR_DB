Technology Stack
**Backend & Frontend**

Python 3

Streamlit – Web application framework

**Data Processing**

Pandas – Data cleaning and transformation

NumPy – Numerical operations

**Visualization**

Plotly – Interactive and professional charts

**Why This Stack?**

Streamlit enables rapid development of dashboards without frontend complexity

Pandas is ideal for handling large, inconsistent tabular datasets like CDRs

Plotly provides interactive charts suitable for investigative analysis

The stack is beginner-friendly, yet powerful enough for real-world analytics




**Project Structure**
cdr_dashboard/
│
├── app.py              # Main Streamlit application
├── utils.py            # Data cleaning & normalization logic
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
│
└── .streamlit/
    └── config.toml     # UI theme configuration




Setup & Installation Instructions (Ubuntu)
1️⃣ Prerequisites

Ensure Python 3 and pip are installed:

python3 --version
pip3 --version


If not installed:

sudo apt update
sudo apt install python3 python3-pip python3-venv -y


**Clone or Create Project Directory**

mkdir cdr_dashboard
cd cdr_dashboard

**Create and Activate Virtual Environment**

python3 -m venv venv
source venv/bin/activate


pip install -r requirements.txt

**How to Run the Application**

From the project root directory:

source venv/bin/activate
streamlit run app.py


**How the Application Works (Architecture Overview)**
1. Data Ingestion

Users upload CDR files via the Streamlit interface

Supported formats: CSV, XLS, XLSX

2. Data Processing & Cleaning

Column names are normalized using a predefined mapping

Timestamps and call durations are safely converted

Empty or invalid rows are removed

This logic is implemented in utils.py

3. Analytics & Visualization

Timeline Analysis
Identifies peak communication hours and unusual activity patterns

**Network Intelligence**
Highlights the most frequently contacted numbers

Anomaly Detection
Flags unusually long calls based on statistical thresholds

**User Interface**

Dark, professional theme suitable for investigation tools

KPI metrics for quick overview

Interactive charts for exploration



**Future Improvements** 

Interactive geographic mapping (cell tower / location tracking)

Communication network graph visualization

Advanced filters (date range, phone number, duration)

Multi-file comparison and aggregation

Exportable investigation reports (PDF / CSV)

Authentication and role-based access

Performance optimization for large datasets




