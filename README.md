
# Intelligent Maintenance Agent

## Project Overview

The Intelligent Maintenance Agent is an AI-powered industrial maintenance application built using Python, Streamlit, Groq API, and SQLite.

The application accepts natural language maintenance complaints, identifies the issue category, assigns a priority level, and stores the classification results in an SQL database.

## Features

- Accepts natural language maintenance complaints.
- Classifies issues into four categories:
  - Electrical
  - Mechanical
  - Sensor
  - Unknown
- Assigns priority levels:
  - Low
  - Medium
  - High
- Generates structured JSON output.
- Validates AI responses using Pydantic.
- Stores maintenance records in SQLite.
- Displays maintenance history.
- Supports downloading maintenance history as JSON.
- Preserves records after application restart.

## Technologies Used

- Python
- Streamlit
- Groq API
- LLM: openai/gpt-oss-20b
- SQLite
- Pydantic
- python-dotenv

## Project Structure

```text
IntelligentMaintenanceAgent/
│
├── database/
│   └── maintenance.db
│
├── logs/
│
├── venv/
│
├── app.py
├── agent.py
├── database.py
├── schemas.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/BALABALAJI-KUKKALA/intelligent-maintenance-agent.git
```

### 2. Navigate to the Project Folder

```bash
cd IntelligentMaintenanceAgent
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Groq API Key

Create a `.env` file in the project root directory.

Add:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Sample Inputs and Outputs

### Example 1: Electrical Issue

Input:

```text
The control panel is producing sparks and a burning smell.
```

Output:

```json
{
  "issue_type": "Electrical",
  "priority": "High"
}
```

### Example 2: Mechanical Issue

Input:

```text
The motor is overheating and making unusual noise.
```

Output:

```json
{
  "issue_type": "Mechanical",
  "priority": "High"
}
```

### Example 3: Sensor Issue

Input:

```text
The temperature sensor is showing incorrect readings.
```

Output:

```json
{
  "issue_type": "Sensor",
  "priority": "Medium"
}
```

### Example 4: Unknown Issue

Input:

```text
I want to learn Python programming.
```

Output:

```json
{
  "issue_type": "Unknown",
  "priority": "Low"
}
```

The application also returns the original complaint and an explanation for each classification.

## Database Design

The application uses SQLite to store maintenance records.

Table: `maintenance_records`

| Column | Description |
|---|---|
| id | Unique record ID |
| complaint | Original maintenance complaint |
| issue_type | Classified issue category |
| priority | Assigned priority |
| explanation | Reason for classification |
| created_at | Record creation timestamp |

## Assumptions

- Complaints are provided in natural language.
- Each complaint is assigned one issue category.
- Each complaint receives one priority level.
- The AI model uses the complaint details to identify the most likely category.
- Overheating, sparks, and burning smells are treated as high-priority warning signs.
- Complaints unrelated to industrial maintenance are classified as Unknown.
- AI classification is an initial assessment and does not replace physical equipment inspection.

## Trade-offs

- The Groq API provides fast AI-powered classification but requires an internet connection and a valid API key.
- SQLite is simple and suitable for a small application but is not ideal for high-concurrency production systems.
- LLM classification is flexible but may occasionally produce incorrect results.
- Pydantic validation ensures that the AI response follows the expected data structure and allowed values.

## Production Improvements

- Use PostgreSQL for larger-scale database management.
- Add user authentication and role-based access.
- Add maintenance alerts and notifications.
- Introduce human review for high-priority complaints.
- Add monitoring, audit logs, and retry mechanisms.
- Evaluate classification accuracy using a larger labeled dataset.
- Deploy the application using a cloud hosting platform.

## Author

Developed as part of an AI Developer Technical Assessment.
