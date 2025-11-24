"""
Main entry point for ResumeCrewAI
"""
import os
from dotenv import load_dotenv
from crew import ResumeCrew

# Load environment variables from .env file (if it exists)
# This won't override existing environment variables
load_dotenv(override=False)

def main():
    """Main function to run the Resume Crew"""
    
    # Check for required API key in environment or .env file
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("=" * 60)
        print("ERROR: OPENAI_API_KEY not found!")
        print("=" * 60)
        print("\nTo fix this, choose one of the following options:\n")
        print("Option 1: Create a .env file (Recommended)")
        print("  Run: cp .env.example .env")
        print("  Then edit .env and add: OPENAI_API_KEY=your_actual_key_here\n")
        print("Option 2: Export as environment variable")
        print("  Run: export OPENAI_API_KEY=your_actual_key_here")
        print("  Then run the script again\n")
        print("Note: If you already set it, make sure it's exported:")
        print("  export OPENAI_API_KEY=your_key  (not just OPENAI_API_KEY=your_key)")
        print("=" * 60)
        return
    
    # Mask the key for security (show only first 7 and last 4 characters)
    masked_key = api_key[:7] + "..." + api_key[-4:] if len(api_key) > 11 else "***"
    print(f"✓ Found OPENAI_API_KEY: {masked_key}")
    
    # Initialize crew
    print("Initializing ResumeCrewAI...")
    crew = ResumeCrew()
    
    # Example usage
    job_description = """
    We are looking for a Senior Software Engineer to join our team.
    
    Requirements:
    - 5+ years of experience in Python and JavaScript
    - Experience with cloud platforms (AWS, Azure, or GCP)
    - Strong problem-solving skills
    - Experience with microservices architecture
    - Knowledge of Docker and Kubernetes
    - Excellent communication skills
    
    Preferred:
    - Experience with machine learning
    - Previous startup experience
    - Open source contributions
    """
    
    existing_resume = """
    John Doe
    Software Engineer
    
    Experience:
    - Software Engineer at Tech Corp (2020-2024)
      * Developed web applications using Python and JavaScript
      * Worked with AWS cloud services
      * Implemented microservices architecture
    
    Skills:
    - Python, JavaScript
    - AWS
    - Docker
    - Problem-solving
    """
    
    company_name = "Tech Startup Inc"
    
    print("\nRunning ResumeCrewAI...")
    print("This may take a few minutes...\n")
    
    try:
        result = crew.run(
            job_description=job_description,
            existing_resume=existing_resume,
            company_name=company_name
        )
        
        print("\n" + "="*50)
        print("RESUME OPTIMIZATION COMPLETE")
        print("="*50 + "\n")
        print(result)
        
        # Save result to file
        output_dir = "outputs"
        os.makedirs(output_dir, exist_ok=True)
        
        output_file = os.path.join(output_dir, "resume_optimization_report.md")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(str(result))
        
        print(f"\nReport saved to: {output_file}")
        
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

