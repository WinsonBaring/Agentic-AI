from crewai import Agent
from langchain_openai import ChatOpenAI

class CompanyResearcher:
    def __init__(self, llm=None):
        self.llm = llm or ChatOpenAI(model="gpt-4", temperature=0.3)
    
    def create_agent(self):
        return Agent(
            role="Company Intelligence Researcher",
            goal="Gather comprehensive information about companies, their culture, values, and what they look for in candidates",
            backstory="""You are a business intelligence researcher specializing in 
            company analysis. You excel at finding information about company culture, 
            values, recent news, and hiring practices. You help understand what makes 
            each company unique and what they value in their employees.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

