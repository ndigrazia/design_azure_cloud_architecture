from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

from design_azure_cloud_architecture.types import IntegratedRequirements

@CrewBase
class AnalyzeRequirementsCrew():
    """Analyze requirements crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def functional_requirements_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['functional_requirements_analyst'], 
            verbose=True
        )

    @agent
    def non_functional_requirements_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['non_functional_requirements_analyst'], 
            verbose=True
        )
    
    @agent
    def requirements_integrator(self) -> Agent:
        return Agent(
            config=self.agents_config['requirements_integrator'], 
            verbose=True
        )

    @task
    def extract_functional_requirements_task(self) -> Task:
        return Task(
            config=self.tasks_config['extract_functional_requirements_task']
        )

    @task
    def extract_non_functional_requirements_task(self) -> Task:
        return Task(
            config=self.tasks_config['extract_non_functional_requirements_task']
        )
    
    @task
    def integrate_requirements_task(self) -> Task:
        return Task(
            config=self.tasks_config['integrate_requirements_task'],
            output_pydantic=IntegratedRequirements
        )

    @crew
    def crew(self) -> Crew:
        """Creates Analyze requirements Crew """
       
        return Crew(
            agents=self.agents, 
            tasks=self.tasks, 
            process=Process.sequential,
            verbose=True,
        )
