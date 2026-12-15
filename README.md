# Kanakku – Sales Data Pipeline
<img width="1906" height="896" alt="Screenshot 2026-12-11 174140" src="https://github.com/user-attachments/assets/5327b47d-ba1e-4b73-8c6d-5177849f8b38" />


**An End-to-End Data Engineering Project for Sales Data Validation, Transformation, and Analytics**


Kanakku is a full-stack data engineering project designed to process inconsistent sales datasets, validate records, identify data quality issues, and generate meaningful business insights through SQL-based analytics.

The project demonstrates practical data engineering concepts, including data ingestion, data validation, data transformation, error handling, SQL analytics, and automated report generation.

## Overview

Real-world sales datasets often contain missing values, duplicate records, inconsistent formats, and invalid entries.

Kanakku addresses these challenges through a structured data processing workflow that transforms raw sales data into clean, analysis-ready information while maintaining rejected records and their corresponding validation reasons.


## Key Features

- Data ingestion and sales dataset processing
- Data validation and quality checks
- Data cleaning and transformation
- Rejected record identification with error reasons
- SQL-based sales analytics
- Interactive React dashboard
- Excel report generation
- FastAPI-based backend integration

## Technology Stack

```

| Component | Technology |
|---|---|
| Frontend | React.js, Vite, JavaScript |
| Backend | Python, FastAPI |
| Data Processing | Pandas, NumPy |
| Database | SQLite |
| Query Language | SQL |
| Reporting | OpenPyXL |
| API | REST API |
| Version Control | Git, GitHub |
```

## Project Architecture

Raw Sales Data → Data Ingestion → Data Validation → Data Cleaning → SQLite Database → SQL Analytics → Business Insights → Excel Reports

Invalid records are separated during validation and stored with their corresponding rejection reasons for traceability.
```
## Project Structure

    kanakku-sales-pipeline/
    |
    |-- backend/
    |   |-- api.py
    |   |-- app.py
    |   |-- analysis.py
    |   |-- businesspulse.html
    |   |-- sales.csv
    |
    |-- frontend/
    |   |-- src/
    |   |-- public/
    |   |-- package.json
    |   |-- vite.config.js
    |
    |-- .gitignore
    |-- README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10+
- Node.js and npm
- Git

### 1. Clone the Repository

    git clone https://github.com/Ragunathapoorva/kanakku-sales-pipeline.git

    cd kanakku-sales-pipeline

### 2. Backend Setup

Navigate to the backend directory.

    cd backend

Create a virtual environment.

    python -m venv venv

Activate the environment on Windows.

    venv\Scripts\activate

Install dependencies.

    pip install fastapi uvicorn python-multipart pandas numpy openpyxl

Start the backend server.

    uvicorn api:app --reload

Backend URL: http://localhost:8000

API Documentation: http://localhost:8000/docs

### 3. Frontend Setup

Open a new terminal and navigate to the frontend directory.

    cd frontend

Install dependencies.

    npm install

Start the development server.

    npm run dev

Frontend URL: http://localhost:5173

## Data Engineering Workflow

1. Data Ingestion – Accept raw sales datasets for processing.
2. Data Validation – Identify missing, invalid, duplicate, and inconsistent records based on implemented validation rules.
3. Data Transformation – Clean and standardize valid records.
4. Error Handling – Separate rejected records and capture validation reasons.
5. Data Storage – Store processed information using SQLite.
6. SQL Analytics – Execute queries to analyze sales performance.
7. Report Generation – Generate Excel reports using Python libraries.

## Business Value

Kanakku demonstrates how data engineering practices can help businesses:

- Improve sales data quality and consistency.
- Identify data validation issues.
- Reduce manual data cleaning efforts.
- Maintain rejected-record traceability.
- Transform raw transactional data into meaningful insights.
- Support data-driven business decisions.

## Future Enhancements

- Automated scheduled ETL pipelines.
- PostgreSQL database integration.
- Cloud-based data processing.
- Pipeline monitoring and logging.
- Automated data quality testing.
- Advanced sales analytics.
- Production deployment and CI/CD integration.

## Deployment

Planned deployment architecture:

- Frontend: Vercel
- Backend API: Render
- Database: Persistent database infrastructure

## Author

**Ragunath S** 

Information Technology Graduate | Aspiring Data Engineer & AI/ML engineer | Full Stack Developer

GitHub: https://github.com/Ragunathapoorva

---

**Kanakku – Transforming raw sales data into reliable business insights.**
