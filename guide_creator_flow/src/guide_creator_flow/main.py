#!/usr/bin/env python
from pyclbr import Class
from random import randint

from pydantic import BaseModel

import json
import os
from typing import List, Dict
from pydantic import BaseModel, Field
from crewai import LLM
from crewai.flow.flow import Flow, listen, start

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
        
def kickoff():
    unstructured_content = open("unstructured_experience_job_history.md", "r").read()
    job_description = open("job_description.md", "r").read()
    
    print("Starting resume flow with sample data")
    if not unstructured_content.strip():
        print("Error: unstructured_experience_job_history.md is empty")
        return

    print(f"Unstructured content: {unstructured_content[:100]}...")

    if not job_description.strip():
        print("Error: job_description.md is empty")
        return
    print(f"Job description length: {len(job_description)}")

    resume_flow = ResumeFlow()
    resume_flow.kickoff(inputs={
        "unstructured_experience_job_history": unstructured_content,
        "job_description": job_description,
        "company_name": "Kinetic Innovative Staffing"
    })


def plot():
    resume_flow = ResumeFlow()
    resume_flow.plot()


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
    resume_flow = ResumeFlow()

    try:
        result = resume_flow.kickoff({"crewai_trigger_payload": trigger_payload})
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the flow with trigger: {e}")


if __name__ == "__main__":
    kickoff()
