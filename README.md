# Healthcare Analytics Lakehouse Platform

## Project Overview

An end-to-end healthcare data engineering platform that ingests, transforms, and analyzes healthcare data using Azure Data Factory, Databricks, PySpark, SQL, and Power BI.

## Technologies

- Python
- SQL
- PySpark
- Azure Data Factory
- Azure Data Lake Storage
- Databricks
- Power BI
- GitHub

## Getting Started

1. Clone the repository
	git clone <repo-url>
2. Configure Azure resources (Data Lake, Data Factory, Databricks)
3. Deploy pipelines and notebooks
4. Run transformations and verify out

# Healthcare Analytics Platform

## Project Overview

The Healthcare Analytics Platform is an end-to-end Data Engineering and Analytics project designed to process, store, analyze, and visualize healthcare data. The platform simulates real-world healthcare operations by managing patient records, hospital information, doctor details, appointments, and treatment data.

The project demonstrates data ingestion, ETL development, database management, SQL analytics, and business intelligence reporting using industry-standard tools.

---

## Architecture

Healthcare Data (CSV Files)
↓
Python ETL Pipeline
↓
PostgreSQL Database
↓
SQL Analytics
↓
Power BI Dashboard

---

## Technologies Used

* Python
* PostgreSQL
* SQL
* Pandas
* Faker
* SQLAlchemy
* Power BI
* GitHub

Future Enhancements:

* Apache Kafka
* PySpark
* Real-Time Streaming Analytics

---

## Dataset Overview

### Patients

* Patient ID
* First Name
* Last Name
* Gender
* Date of Birth
* City
* State
* Insurance Provider

### Doctors

* Doctor ID
* Doctor Name
* Specialization
* Hospital ID

### Hospitals

* Hospital ID
* Hospital Name
* City
* State
* Capacity

### Appointments

* Appointment ID
* Patient ID
* Doctor ID
* Appointment Date
* Appointment Status

### Treatments

* Treatment ID
* Patient ID
* Diagnosis
* Treatment Type
* Treatment Date

---

## ETL Pipeline

1. Generated healthcare datasets using Python and Faker.
2. Stored datasets as CSV files.
3. Loaded data into PostgreSQL using Python ETL scripts.
4. Performed data validation and quality checks.
5. Executed SQL analytics queries for reporting.
6. Connected PostgreSQL to Power BI for visualization.

---

## SQL Analytics

The platform provides insights including:

* Total Patients
* Total Hospitals
* Total Doctors
* Total Appointments
* Appointment Status Analysis
* Diagnosis Analysis
* Doctor Specialization Analysis

---

## Power BI Dashboards

### Executive Dashboard

* Total Patients
* Total Hospitals
* Total Doctors
* Total Appointments

### Appointment Analytics

* Appointment Status Distribution

### Disease Analytics

* Diagnosis Trends

### Doctor Analytics

* Doctors by Specialization

---

## Project Results

* 1,000 Patient Records
* 100 Doctor Records
* 20 Hospital Records
* 5,000 Appointment Records
* 3,000 Treatment Records

---

## Business Value

This platform enables healthcare organizations to:

* Monitor patient activity
* Analyze treatment trends
* Track appointment performance
* Evaluate doctor specialization distribution
* Support operational decision-making through analytics

---

## Future Enhancements

* Implement Apache Kafka for real-time event streaming.
* Process streaming healthcare events using PySpark.
* Build automated data pipelines.
* Add advanced healthcare KPI reporting.
* Deploy dashboards to cloud platforms.

---

## Author

Nikhil D'Cruz

Healthcare Analytics Platform | Data Engineering Project


