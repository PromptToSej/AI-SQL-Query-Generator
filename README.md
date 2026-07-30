# AI SQL Query Generator

## Overview

AI SQL Query Generator converts natural language into SQL queries using Large Language Models (LLMs). Users can ask questions in plain English, and the application automatically generates and executes SQL queries on a MySQL database.


## Features

* Natural Language to SQL conversion
* LLM integration using Ollama and Llama3
* MySQL database connectivity
* Execute generated SQL queries
* Display query results in a user-friendly dashboard
* 500+ employee records for testing



## Technologies Used
* Python
* MySQL
* Ollama
* Llama3
* Streamlit
* Pandas


## Project Workflow
User Question → LLM → SQL Generation → Database Execution → Results Display


## Sample Queries
* Show employees earning more than 50000
* Show all employees from Pune
* Count employees in each department
* Show highest salary in IT department
* Show top 5 youngest employees


## Skills Demonstrated
* Python Programming
* SQL Query Generation
* Prompt Engineering
* LLM Integration
* Database Connectivity
* Streamlit Dashboard Development
* Generative AI Applications


## Future Enhancements
* Support multiple tables
* Query explanation feature
* Database schema upload
* Chat history
* Export results to CSV
* Support PostgreSQL and SQL Server



# Project Structure
AI_SQL_Query_Generator/
│
├── app.py
├── database.py
├── sql_generator.py
├── create_database.py
├── employee_data.csv
├── requirements.txt
├── README.md
├── prompts.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── database/
    └── company.db



## Project Workflow
User enters English query
        ↓
Python Application
        ↓
Ollama LLM (Llama3)
        ↓
Generate SQL Query
        ↓
Validate SQL
        ↓
Execute on MySQL Database
        ↓
Display Results