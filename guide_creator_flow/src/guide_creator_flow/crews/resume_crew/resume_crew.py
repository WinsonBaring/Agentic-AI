from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task, tool
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import FileReadTool
from typing import List

# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class ResumeCrew():
    """ResumeCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @tool
    def read_file(self) -> FileReadTool:
        return FileReadTool()

    @agent
    def resume_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['resume_writer'], # type: ignore[index]
            verbose=True
        )

    @task
    def create_resume(self) -> Task:
        
        return Task(
            config=self.tasks_config['create_resume'], # type: ignore[index]
            output_file='output/resume.md',
        )

    @crew
    def crew(self) -> Crew:
        """Creates the ResumeCrew crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
