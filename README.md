### Automated Weather Data Pipeline (Cron → Python → HTTP → Python → S3 → SNS)
📌 Overview

This project creates a serverless weather data pipeline using n8n workflows integrated with AWS services. It automatically fetches weather data for multiple cities, processes the data, stores it in Amazon S3, and sends a daily weather summary via Amazon SNS.

The workflow runs automatically on a schedule (via Cron).

## ⚡ Workflow Flow

- Cron (Scheduler) → Triggers the workflow daily.

- Python (Generate Cities) → Prepares a list of cities to fetch weather for.

- HTTP Request → Fetches weather data from the OpenWeather API.

- Python (Process Data) → Formats and aggregates weather results into JSON + text summary.

- S3 Upload → Saves the JSON summary to Amazon S3.

- SNS Publish → Sends the summary as a notification via Amazon SNS.

## 🛠 Tools Used

- n8n → A workflow automation tool that connects different services with low-code logic.

- AWS S3 → Stores the weather summary files for history/analytics.

- AWS SNS → Publishes weather updates to subscribers.

- OpenWeather API → Provides real-time weather data.

- Python (inside n8n) → Custom nodes for generating city lists and processing API responses.

## ❓ Why n8n?

n8n was used because it provides a flexible way to:

- Automate workflows without needing a full backend.

- Integrate multiple services (AWS, APIs, Python) in a single flow.

- Run scheduled jobs (like a daily weather fetch).

- Add custom logic using Python nodes where needed.

