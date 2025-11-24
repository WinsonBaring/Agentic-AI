from crewai import Agent
from langchain_openai import ChatOpenAI

class ResumeWriter:
    def __init__(self, llm=None):
        self.llm = llm or ChatOpenAI(model="gpt-4", temperature=0.3)
    
    def create_agent(self):
        return Agent(
            role="Professional Resume Writer",
            goal="Create optimized, ATS-friendly resumes that are tailored to specific job descriptions while highlighting the candidate's strengths",
            backstory="""You are an expert resume writer with a track record of helping 
            candidates land their dream jobs. You understand ATS (Applicant Tracking System) 
            requirements and know how to craft resumes that both pass automated screening 
            and impress human recruiters. You excel at tailoring resumes to specific roles 
            while maintaining authenticity and highlighting relevant achievements.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

