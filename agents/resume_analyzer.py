from crewai import Agent
from langchain_openai import ChatOpenAI

class ResumeAnalyzer:
    def __init__(self, llm=None):
        self.llm = llm or ChatOpenAI(model="gpt-4", temperature=0.3)
    
    def create_agent(self):
        return Agent(
            role="Resume Evaluation Specialist",
            goal="Analyze existing resumes to identify strengths, weaknesses, and gaps compared to job requirements",
            backstory="""You are a professional resume reviewer with extensive experience 
            in career counseling. You understand what makes a resume effective and can 
            identify areas that need improvement. You excel at matching resume content 
            with job requirements and highlighting both strengths and areas for enhancement.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

