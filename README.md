# Resume Analysis App

## Overview
The Resume Analysis App is a tool designed to help students and professionals enhance their resumes by providing insights and suggestions based on their content. The application allows users to upload their resumes in PDF format and receive instant feedback on key skills, project descriptions, and overall clarity.

## Features
- **Resume Upload**: Users can upload their resumes in PDF format.
- **Highlight Extraction**: The app extracts key skills, projects, and keywords from the uploaded resume.
- **Resume Rating**: Users receive a quick rating (out of 10) for clarity and impact.
- **Improvement Suggestions**: The app provides actionable suggestions for each section of the resume.
- **Professional Summary Generation**: A concise 2-line professional summary is generated for the top of the resume.
- **Job Title Comparison** (Optional): Users can compare their resumes against a target job title to identify missing skills.

## Project Structure
```
resume-analysis-app
├── src
│   ├── app.py
│   ├── resume_parser
│   │   └── __init__.py
│   ├── analysis
│   │   └── __init__.py
│   ├── suggestions
│   │   └── __init__.py
│   ├── summary_generator
│   │   └── __init__.py
│   └── utils
│       └── __init__.py
├── requirements.txt
├── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd resume-analysis-app
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Run the application:
   ```
   python src/app.py
   ```
2. Open your web browser and go to `http://localhost:5000`.
3. Upload your resume and receive instant feedback.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.