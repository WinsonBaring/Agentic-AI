#!/usr/bin/env python
from pyclbr import Class
from random import randint

from pydantic import BaseModel

from crewai.flow import Flow, listen, start

from guide_creator_flow.crews.poem_crew.poem_crew import PoemCrew
from guide_creator_flow.crews.resume_crew.resume_crew import ResumeCrew
from guide_creator_flow.crews.job_research_crew.job_research_crew import JobResearchCrew


class ResearchState(BaseModel):
    job_description: str = ""
    unstructured_experience_job_history: str = ""
    company_research_result: str = ""
    company_name: str = ""


class ResumeFlow(Flow[ResearchState]):

    pass
    @start()
    def init_resume(self,unstructured_experience_job_history:str,job_description:str, company_name:str):

        print("Starting resume research")
        print(f"Unstructured experience: {unstructured_experience_job_history[:100]}...")
        print(f"Job Description: {job_description}")
        print(f"Company: {company_name}")

        # Set the inputs for the next step
        self.state.unstructured_experience_job_history = unstructured_experience_job_history
        self.state.job_description = job_description
        self.state.company_name = company_name
        

    @listen(init_resume)
    def research_resume_and_job(self):
        print("Researching resume and job description for company:", self.state.company_name)
        print(f"Unstructured experience: {self.state.unstructured_experience_job_history[:100]}...")
        print(f"Job Description: {self.state.job_description[:100]}...")
        print(f"Company: {self.state.company_name}")
        result = JobResearchCrew().crew().kickoff(inputs={
            "company_name": self.state.company_name,
        })
        self.state.research_result = result.raw

        print(f"Research result: {result.raw}")

    @listen(research_resume_and_job)
    def resume_creation(self):
        # base on the company research, job description, and history of all my experience, generate a tailored resume

        # For now, just save the research results
        result = ResumeCrew().crew().kickoff(inputs={
            "research_summary": self.state.research_result,
            "job_description": self.state.job_description,
            "unstructured_experience_job_history": self.state.unstructured_experience_job_history,
        })
        print(f"Resume creation result: {result.raw}")
        print(f"Resume creation raw output: {result.raw}")
        


class PoemState(BaseModel):
    sentence_count: int = 1
    poem: str = ""
class PoemFlow(Flow[PoemState]):



    # @start()
    # def generate_sentence_count(self, crewai_trigger_payload: dict = None):
    #     print("Generating sentence count")

    #     # Use trigger payload if available
    #     if crewai_trigger_payload:
    #         # Example: use trigger data to influence sentence count
    #         self.state.sentence_count = crewai_trigger_payload.get('sentence_count', randint(1, 5))
    #         print(f"Using trigger payload: {crewai_trigger_payload}")
    #     else:
    #         self.state.sentence_count = randint(1, 5)

    @listen(generate_sentence_count)
    def generate_poem(self):
        print("Generating poem")
        result = (
            PoemCrew()
            .crew()
            .kickoff(inputs={"sentence_count": self.state.sentence_count})
        )

        print("Poem generated", result.raw)
        self.state.poem = result.raw

    @listen(generate_poem)
    def save_poem(self):
        print("Saving poem")
        with open("poem.txt", "w") as f:
            f.write(self.state.poem)


def kickoff():
    
    print("Starting resume flow with sample data")
    if not os.path.exists("guide_creator_flow/unstructured_experience_job_history.md"):
        print("Error: unstructured_experience_job_history.md not found")
        return


    if not os.path.exists("guide_creator_flow/job_description.md"):
        print("Error: job_description.md not found")
        return

    resume_flow = ResumeFlow()
    resume_flow.kickoff(inputs={
        "unstructured_experience_job_history": open("guide_creator_flow/unstructured_experience_job_history.md", "r").read(),
        "job_description": open("guide_creator_flow/job_description.md", "r").read(),
        "company": "Crew AI"
    })


def plot():
    poem_flow = PoemFlow()
    poem_flow.plot()


def run_with_trigger():
    """
    Run the flow with trigger payload.
    """
    import json
    import sys

    # Get trigger payload from command line argument
    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    # Create flow and kickoff with trigger payload
    # The @start() methods will automatically receive crewai_trigger_payload parameter
    poem_flow = PoemFlow()

    try:
        result = poem_flow.kickoff({"crewai_trigger_payload": trigger_payload})
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the flow with trigger: {e}")


if __name__ == "__main__":
    kickoff()
