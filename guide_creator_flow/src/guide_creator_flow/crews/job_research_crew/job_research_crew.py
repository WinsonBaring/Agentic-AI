from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.tools import tool
from crewai_tools import SerperDevTool, FileReadTool, FileWriterTool

from typing import List

from guide_creator_flow import tools
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class JobResearchCrew():
    """JobResearchCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]
    
    @tool
    def file_read_tool(self) -> FileReadTool:
        """A tool to read content from any file."""
        # Initialize without a specific path to allow the agent to decide which file to read at runtime
        return FileReadTool() 

    @tool
    def file_write_tool(self) -> FileWriterTool:
        """A tool to write content to a specified file."""
        # Initialize without specifying a directory to allow the agent to specify file path and content at runtime
        return FileWriterTool()

    
    @tool
    def search_tool(self):
        """Search tool for finding information about companies and industries."""
        return SerperDevTool()


    @agent
    def researcher(self) -> Agent:

        return Agent(
            config=self.agents_config['researcher_analyst'], # type: ignore[index]
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
            verbose=True,
        )

    def crew(self) -> Crew:
        """Creates the JobResearchCrew crew"""

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
