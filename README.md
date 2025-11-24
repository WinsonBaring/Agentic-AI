# ResumeCrewAI - AI-Powered Resume Builder

An agentic AI system built with CrewAI that helps create optimized, tailored resumes for specific job applications.

## Features

- **Job Analyzer**: Extracts and analyzes requirements from job postings
- **Resume Analyzer**: Evaluates your existing resume against job requirements
- **Company Researcher**: Gathers insights about potential employers
- **Resume Writer**: Generates optimized resumes tailored to job descriptions
- **Report Generator**: Compiles findings into comprehensive reports

## Setup

### Quick Setup (Recommended)

Run the setup script:
```bash
./setup.sh
```

This will:
- Create a virtual environment
- Install all dependencies
- Create a `.env` file from `.env.example`

### Manual Setup

1. **Create virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your API keys
   ```

4. **Required API Keys**:
   - `OPENAI_API_KEY`: Required for LLM functionality (get it from [OpenAI](https://platform.openai.com/api-keys))
   - `SERPER_API_KEY`: Optional, for enhanced web search capabilities

## Usage

### Running the Example

```bash
python main.py
```

This will run with example data. Edit `main.py` to use your own job description and resume.

### Using as a Module

```python
from crew import ResumeCrew

# Initialize the crew
crew = ResumeCrew()

# Run the crew with job description and existing resume
result = crew.run(
    job_description="Your job description here...",
    existing_resume="Your existing resume content here...",
    company_name="Company Name"  # Optional
)

# The result contains the optimized resume and analysis report
print(result)
```

The output will be saved to `outputs/resume_optimization_report.md`

## Project Structure

```
ResumeCrewAI/
├── agents/
│   ├── __init__.py
│   ├── job_analyzer.py
│   ├── resume_analyzer.py
│   ├── company_researcher.py
│   ├── resume_writer.py
│   └── report_generator.py
├── tasks/
│   ├── __init__.py
│   └── resume_tasks.py
├── tools/
│   ├── __init__.py
│   └── resume_tools.py
├── crew.py
├── main.py
├── setup.sh
├── requirements.txt
├── .env.example
├── .gitignore
├── outputs/          # Generated reports and resumes
├── resumes/          # Resume storage (optional)
└── reports/          # Additional reports (optional)
```

## License

MIT

