\# Airline Flight Delay Analytics — System Architecture



```mermaid

flowchart TD

&#x20;   A\["Kaggle 2015 Airline Dataset"]



&#x20;   A --> B\["Raw CSV Files"]

&#x20;   B --> C\["Hadoop HDFS"]



&#x20;   C --> D\["Apache Hive"]

&#x20;   D --> E\["External CSV Tables"]

&#x20;   E --> F\["Hive Analytics Queries"]



&#x20;   D --> G\["Partitioned ORC Tables"]

&#x20;   G --> H\["Snappy Compression"]



&#x20;   F --> I\["Analytics Export"]

&#x20;   I --> J\["Dashboard CSV Files"]



&#x20;   G --> K\["Python Data Processing"]

&#x20;   K --> L\["Feature Engineering"]

&#x20;   L --> M\["Historical Features"]

&#x20;   M --> N\["Chronological Train/Test Split"]



&#x20;   N --> O\["SGD Classifier"]

&#x20;   N --> P\["Random Forest"]



&#x20;   O --> Q\["Model Evaluation"]

&#x20;   P --> Q



&#x20;   Q --> R\["Saved SGD Model"]

&#x20;   R --> S\["Prediction Engine"]



&#x20;   J --> T\["Streamlit Dashboard"]

&#x20;   S --> T



&#x20;   T --> U\["Interactive Analytics"]

&#x20;   T --> V\["Flight Delay Prediction"]

&#x20;   T --> W\["Model Performance"]

```



