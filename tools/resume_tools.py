"""
Tools for the Resume Crew agents.
These can be extended with web scraping, file reading, etc.
"""

from crewai_tools import (
    WebsiteSearchTool,
    FileReadTool,
    DirectoryReadTool,
)

class ResumeTools:
    """Collection of tools available to resume crew agents"""
    
    def __init__(self):
        # Lazy initialization to avoid import-time errors
        self._company_research = None
        self._file_reader = None
        self._directory_reader = None
    
    @property
    def company_research(self):
        """Web search tool for company research"""
        if self._company_research is None:
            try:
                # Try to initialize WebsiteSearchTool
                # This may require additional setup or API keys
                self._company_research = WebsiteSearchTool()
            except Exception as e:
                # Fallback if WebsiteSearchTool fails to initialize
                # The agent can still work without web search
                print(f"Warning: WebsiteSearchTool initialization failed: {e}")
                print("Company research will work without web search capabilities.")
                self._company_research = None
        return self._company_research
    
    @property
    def file_reader(self):
        """File reading tool"""
        if self._file_reader is None:
            self._file_reader = FileReadTool()
        return self._file_reader
    
    @property
    def directory_reader(self):
        """Directory reading tool"""
        if self._directory_reader is None:
            self._directory_reader = DirectoryReadTool()
        return self._directory_reader

