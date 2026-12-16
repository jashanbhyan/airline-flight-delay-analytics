\# ✈️ Airline Flight Delay Prediction \& Analytics System



An end-to-end Big Data analytics and Machine Learning project that analyzes historical US airline flight data, identifies delay patterns, and predicts the likelihood of flight delays.



The project integrates \*\*Hadoop HDFS, Apache Hive, Python, Scikit-learn, Streamlit, and Plotly\*\* to build a complete data engineering and analytics workflow.



\---



\## 1. Project Objectives



\- Process millions of historical airline flight records.

\- Store and analyze structured flight data using Hadoop and Hive.

\- Build optimized ORC tables with partitioning and compression.

\- Identify airline, airport, route, and time-based delay patterns.

\- Train and evaluate Machine Learning classification models.

\- Provide an interactive dashboard for analytics and flight delay prediction.



\## 2. Technology Stack



| Technology | Purpose |

|---|---|

| Python | Data processing and ML |

| Hadoop HDFS | Distributed data storage |

| Apache Hive | SQL-based Big Data analytics |

| ORC + Snappy | Optimized columnar storage |

| Pandas \& NumPy | Data preparation |

| Scikit-learn | Machine Learning |

| Streamlit | Interactive dashboard |

| Plotly | Data visualization |

| Joblib | Model persistence |



\## 3. Dataset



\*\*Source:\*\* Kaggle – 2015 US Airline Flight Delays



The dataset contains historical flight information, including:



\- Airline

\- Origin and destination airports

\- Scheduled departure and arrival times

\- Departure and arrival delays

\- Flight distance

\- Cancellation and diversion information



\### Data Processing



| Description | Records |

|---|---:|

| Original flight records | 5,819,079 |

| Processed records | 5,729,195 |

| Delayed flights | 1,016,536 |

| On-time / early flights | 4,712,659 |



A flight is classified as delayed when its departure delay exceeds 15 minutes.



Cancelled flights and records without departure delay are excluded from the prediction dataset.



\## 4. Big Data Architecture



1\. Raw CSV datasets are stored in HDFS.

2\. Hive external tables provide SQL access to processed data.

3\. Analytical queries calculate delay statistics.

4\. Data is converted into partitioned ORC tables using Snappy compression.

5\. Hive analytics results are exported for the Streamlit dashboard.

6\. Python prepares features and trains Machine Learning models.



\## 5. Hive Analytics



The project performs the following analysis:



\- Airline-wise delay percentages.

\- Airport-wise flight volume and delay rates.

\- Route-wise delay analysis.

\- Monthly flight delay patterns.

\- Day-of-week delay analysis.

\- Scheduled departure-hour analysis.

\- Departure delay versus arrival delay comparison.



\### Selected Findings



\- Spirit Airlines recorded the highest airline delay percentage at approximately 26.52%.

\- Hawaiian Airlines recorded the lowest at approximately 6.87%.

\- June had the highest monthly delay percentage at approximately 22.81%.

\- Monday recorded the highest weekly delay percentage at approximately 18.89%.

\- 20:00 was the scheduled departure hour with the highest delay percentage at approximately 26.95%.



\## 6. ORC Storage Optimization



The project compares CSV and ORC storage and query performance.



| Metric | CSV | ORC |

|---|---:|---:|

| Storage size | \~575 MiB | \~174.6 MiB |

| Storage reduction | — | \~69.6% |



A sample Hive aggregation benchmark showed:



\- CSV execution time: 60.598 seconds.

\- ORC execution time: 54.102 seconds.

\- CSV HDFS read: 603,143,150 bytes.

\- ORC HDFS read: 167,476 bytes.



These are results from one benchmark run, not a guarantee of performance for every query.



\## 7. Machine Learning



\### Feature Engineering



The model uses:



\- Month, day and day of week.

\- Airline and flight route.

\- Scheduled flight duration and distance.

\- Cyclical departure and arrival time features.

\- Historical delay rates for airline, route, origin airport and destination airport.



Historical features use previously observed flight outcomes rather than the current flight's outcome.



\### Model Training



The project compares:



\- SGD Classifier.

\- Random Forest Classifier.



The dataset is divided chronologically:



\- Training period: January–October 2015.

\- Test period: November–December 2015.



A validation set is used to select the classification threshold.



\### Model Performance



| Metric | SGD Classifier | Random Forest |

|---|---:|---:|

| Accuracy | 42.84% | 64.70% |

| Precision | 20.92% | 24.46% |

| Recall | 83.11% | 50.05% |

| F1 Score | 33.42% | 32.86% |

| ROC-AUC | 0.6401 | 0.6319 |

| PR-AUC | 0.2542 | 0.2443 |



\*\*Selected model: SGD Classifier\*\*



SGD was selected for its higher recall and slightly better F1, ROC-AUC and PR-AUC in this experiment.



Its high recall comes with lower precision and more false-positive delay alerts. The model is therefore more suitable for identifying potentially delayed flights than for making highly precise delay claims.



\## 8. Interactive Streamlit Dashboard



The dashboard contains six sections:



1\. \*\*Overview\*\* – Flight volume and overall delay statistics.

2\. \*\*Airline Analytics\*\* – Airline-wise performance.

3\. \*\*Airport \& Route Analytics\*\* – Airport and route comparisons.

4\. \*\*Time-Based Analytics\*\* – Monthly, weekly and hourly patterns.

5\. \*\*Flight Prediction\*\* – Predict delay probability using flight details.

6\. \*\*Model Performance\*\* – Confusion matrix, metrics and model comparison.



\## 9. Project Structure



```text

airline-flight-delay/

│

├── app.py

├── prediction\_engine.py

├── prepare\_data.py

├── improve\_features.py

├── historical\_features\_full.py

├── split\_historical.py

├── train\_model.py

│

├── dataset/

│   ├── raw/

│   ├── processed/

│   └── ml/

│

├── dashboard\_data/

│   └── ready/

│

├── models/

│   └── final\_sgd\_model.joblib

│

└── README.md

```



Additional scripts, Hive query files and intermediate outputs are maintained in the project directory.



\## 10. Run the Dashboard



Activate the Python environment:



```cmd

ml\_env\\Scripts\\activate

```



Navigate to the project folder:



```cmd

cd /d C:\\airline-flight-delay

```



Launch Streamlit:



```cmd

streamlit run app.py

```



Open the local dashboard:



```text

http://localhost:8501

```



Ensure the required dashboard CSV files, prediction model, lookup files and raw airport reference data are available before running the application.



\## 11. Limitations



\- Model training and evaluation use historical 2015 data.

\- Future airline operations and delay patterns may differ.

\- Model performance is moderate, with a substantial false-positive rate.

\- Predictions should be treated as estimates, not guaranteed flight outcomes.

\- The dashboard currently uses exported historical Hive analytics.



\## 12. Future Improvements



\- Train and evaluate on more recent flight datasets.

\- Improve precision while maintaining useful recall.

\- Experiment with XGBoost and LightGBM.

\- Deploy the prediction service through an API.

\- Automate data ingestion and model retraining.

\- Integrate real-time flight information.

\- Add monitoring for prediction quality and data drift.



\## 13. Conclusion



This project demonstrates an end-to-end Big Data and Machine Learning workflow, combining distributed storage, Hive-based analytics, feature engineering, predictive modeling and interactive visualization.



It provides practical experience in data engineering, Big Data processing, analytical SQL, Machine Learning and dashboard development.



\---



\*\*Project Category:\*\* Big Data Analytics + Machine Learning  

\*\*Dataset:\*\* 2015 US Airline Flight Delays  

\*\*Interface:\*\* Streamlit  

\*\*Prediction:\*\* SGD Classifier



### System Architecture Diagram

The following diagram illustrates the complete data pipeline, from raw Kaggle data ingestion to Hive analytics, Machine Learning and the Streamlit dashboard.

```mermaid
flowchart TD
    A["Kaggle Dataset"] --> B["Raw CSV"]
    B --> C["Hadoop HDFS"]
    C --> D["Apache Hive"]
    D --> E["CSV External Tables"]
    D --> F["Partitioned ORC + Snappy"]

    E --> G["Hive Analytics"]
    G --> H["Dashboard CSV Exports"]

    F --> I["Python Feature Engineering"]
    I --> J["SGD / Random Forest"]
    J --> K["Model Evaluation"]
    K --> L["Saved SGD Model"]
    L --> M["Prediction Engine"]

    H --> N["Streamlit Dashboard"]
    M --> N
```
