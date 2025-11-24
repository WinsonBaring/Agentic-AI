"""
Main Crew orchestration for ResumeCrewAI
"""
import os
from dotenv import load_dotenv
from crewai import Crew, Process
from langchain_openai import ChatOpenAI

from agents import (
    JobAnalyzer,
    ResumeAnalyzer,
    CompanyResearcher,
    ResumeWriter,
    ReportGenerator,
)
from tasks.resume_tasks import ResumeTasks
from tools.resume_tools import ResumeTools

# Load environment variables
load_dotenv()

class ResumeCrew:
    def __init__(self):
        # Initialize LLM
        self.llm = ChatOpenAI(
            model=os.getenv("OPENAI_MODEL", "gpt-4"),
            temperature=0.3
        )
        
        # Initialize agents
        self.job_analyzer_agent = JobAnalyzer(self.llm).create_agent()
        self.resume_analyzer_agent = ResumeAnalyzer(self.llm).create_agent()
        self.company_researcher_agent = CompanyResearcher(self.llm).create_agent()
        self.resume_writer_agent = ResumeWriter(self.llm).create_agent()
        self.report_generator_agent = ReportGenerator(self.llm).create_agent()
        
        # Add tools to agents
        tools = ResumeTools()
        if tools.company_research:
            self.company_researcher_agent.tools = [tools.company_research]
        
        # Initialize tasks
        self.tasks = ResumeTasks()
    
    def run(self, job_description: str, existing_resume: str, company_name: str = None):
        """
        Run the resume optimization crew
        
        Args:
            job_description: The job description to analyze
            existing_resume: The candidate's existing resume
            company_name: Optional company name for research
        
        Returns:
            The final report from the crew
        """
        # Extract company name from job description if not provided
        if not company_name:
            # Simple extraction - can be enhanced
            company_name = "the company"
        
        # Create tasks
        job_analysis_task = self.tasks.analyze_job_description(
            self.job_analyzer_agent,
            job_description
        )
        
        resume_analysis_task = self.tasks.analyze_existing_resume(
            self.resume_analyzer_agent,
            existing_resume,
            job_analysis_task.output
        )
        
        company_research_task = self.tasks.research_company(
            self.company_researcher_agent,
            company_name,
            job_description
        )
        
        resume_writing_task = self.tasks.write_optimized_resume(
            self.resume_writer_agent,
            existing_resume,
            job_analysis_task.output,
            resume_analysis_task.output,
            company_research_task.output
        )
        
        report_generation_task = self.tasks.generate_report(
            self.report_generator_agent,
            job_analysis_task.output,
            resume_analysis_task.output,
            company_research_task.output,
            resume_writing_task.output
        )
        
        # Create crew
        crew = Crew(
            agents=[
                self.job_analyzer_agent,
                self.resume_analyzer_agent,
                self.company_researcher_agent,
                self.resume_writer_agent,
                self.report_generator_agent,
            ],
            tasks=[
                job_analysis_task,
                resume_analysis_task,
                company_research_task,
                resume_writing_task,
                report_generation_task,
            ],
            process=Process.sequential,
            verbose=True,
        )
        
        # Execute crew
        result = crew.kickoff()
        
        return result

