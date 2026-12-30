# External API Data Collector

A Python application that retrieves data from an external REST API, extracts selected fields from the response, and stores the resulting records locally in JSON format.

## Features

- Sends HTTP GET requests to an external API.
- Retrieves posts filtered by user ID.
- Handles common HTTP request errors.
- Extracts selected fields from API responses.
- Saves extracted records in JSON format.
- Creates the output directory automatically when required.

## Project Structure

```text
03-external-api-data-collector/
│
├── output/
├── main.py
├── api_client.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies Used

- Python
- Requests
- REST API
- JSON
- pathlib
- Exception handling

## Requirements

- Python 3.10 or later
- Python package: requests

Install the dependency:

```bash
pip install -r requirements.txt
```

## How to Run

Run the application from the project directory:

```bash
python main.py
```

The application retrieves posts associated with user ID 1 from JSONPlaceholder, extracts the selected fields, and saves them to:

```text
output/posts.json
```

## Data Processing Workflow

1. Send an HTTP GET request to the API.
2. Check the HTTP response status.
3. Retrieve the JSON response.
4. Extract the required fields from each record.
5. Save the extracted records to a local JSON file.

## Learning Objectives

This project demonstrates:

- Making HTTP requests using Python.
- Understanding API response objects.
- Working with query parameters.
- Handling HTTP and network-related exceptions.
- Extracting information from JSON data.
- Saving structured data locally.
- Organising an application into separate Python modules.

## Current Limitations

- The application currently uses a predefined API endpoint.
- The query parameter is fixed to user ID 1.
- The extracted fields are predefined.
- The application uses local JSON storage rather than a database.
- It does not currently provide a configurable command-line interface.

## Future Improvements

- Allow users to specify query parameters.
- Support multiple API endpoints.
- Add more robust handling of invalid JSON responses.
- Introduce configurable output formats.
- Add logging and automated tests as these concepts are covered in the learning roadmap.

---

**Project Status:** Learning-stage application.
