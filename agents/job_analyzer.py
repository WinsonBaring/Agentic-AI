from crewai import Agent
from langchain_openai import ChatOpenAI

class JobAnalyzer:
    def __init__(self, llm=None):
        self.llm = llm or ChatOpenAI(model="gpt-4", temperature=0.3)
    
    def create_agent(self):
        return Agent(
            role="Job Requirements Analyst",
            goal="Extract and analyze key requirements, skills, and qualifications from job descriptions to understand what employers are looking for",
            backstory="""You are an expert HR professional with years of experience in 
            analyzing job postings. You have a keen eye for identifying the most important 
            requirements, preferred qualifications, and key skills that employers value. 
            You excel at breaking down complex job descriptions into actionable insights.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

