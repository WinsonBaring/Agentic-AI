from crewai import Task
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from crewai import Agent

class ResumeTasks:
    def __init__(self):
        pass
    
    def analyze_job_description(self, agent: "Agent", job_description: str) -> Task:
        return Task(
            description=f"""
            Analyze the following job description and extract:
            1. Required skills and qualifications
            2. Preferred qualifications
            3. Key responsibilities
            4. Company culture indicators
            5. Keywords and phrases that should appear in the resume
            
            Job Description:
            {job_description}
            
            Provide a structured analysis that will help tailor the resume effectively.
            """,
            agent=agent,
            expected_output="A structured analysis containing required skills, preferred qualifications, key responsibilities, company culture indicators, and important keywords."
        )
    
    def analyze_existing_resume(self, agent: "Agent", existing_resume: str, job_analysis: str) -> Task:
        return Task(
            description=f"""
            Analyze the existing resume against the job requirements analysis.
            
            Existing Resume:
            {existing_resume}
            
            Job Requirements Analysis:
            {job_analysis}
            
            Evaluate:
            1. Strengths that align with job requirements
            2. Gaps or missing qualifications
            3. Areas that need enhancement
            4. Keywords that are present or missing
            5. Overall match score and recommendations
            
            Provide actionable insights for improving the resume.
            """,
            agent=agent,
            expected_output="A comprehensive resume evaluation report with strengths, gaps, missing keywords, and specific recommendations for improvement.",
            context=[job_analysis]
        )
    
    def research_company(self, agent: "Agent", company_name: str, job_description: str) -> Task:
        return Task(
            description=f"""
            Research the company mentioned in the job description to understand:
            1. Company culture and values
            2. Recent news and developments
            3. What they value in employees
            4. Industry position and reputation
            5. Hiring practices and preferences
            
            Company: {company_name}
            Job Description Context: {job_description}
            
            Provide insights that can help tailor the resume to align with company values.
            """,
            agent=agent,
            expected_output="A comprehensive company research report with culture insights, values, recent developments, and hiring preferences."
        )
    
    def write_optimized_resume(self, agent: "Agent", existing_resume: str, job_analysis: str, resume_analysis: str, company_research: str) -> Task:
        return Task(
            description=f"""
            Create an optimized resume tailored to the job description.
            
            Use the following information:
            1. Existing Resume: {existing_resume}
            2. Job Analysis: {job_analysis}
            3. Resume Analysis: {resume_analysis}
            4. Company Research: {company_research}
            
            Requirements:
            - Tailor content to match job requirements
            - Include relevant keywords naturally
            - Highlight achievements that align with job needs
            - Maintain ATS-friendly format
            - Keep it authentic and truthful
            - Ensure all sections are well-structured
            
            Generate a complete, optimized resume.
            """,
            agent=agent,
            expected_output="A complete, optimized resume in a structured format (text or markdown) that is tailored to the job description, ATS-friendly, and highlights relevant qualifications.",
            context=[job_analysis, resume_analysis, company_research]
        )
    
    def generate_report(self, agent: "Agent", job_analysis: str, resume_analysis: str, company_research: str, optimized_resume: str) -> Task:
        return Task(
            description=f"""
            Compile a comprehensive report that includes:
            1. Executive Summary
            2. Job Requirements Analysis Summary
            3. Resume Evaluation Summary
            4. Company Research Insights
            5. Key Recommendations
            6. Optimized Resume
            7. Action Items
            
            Use the following information:
            - Job Analysis: {job_analysis}
            - Resume Analysis: {resume_analysis}
            - Company Research: {company_research}
            - Optimized Resume: {optimized_resume}
            
            Create a professional, well-structured report that the candidate can use for their job application.
            """,
            agent=agent,
            expected_output="A comprehensive, well-structured report in markdown format containing all analysis summaries, the optimized resume, recommendations, and action items.",
            context=[job_analysis, resume_analysis, company_research, optimized_resume]
        )

