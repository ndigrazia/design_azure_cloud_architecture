#!/usr/bin/env python
from random import randint

from pydantic import BaseModel, Field

from typing import Optional

from crewai.flow import Flow, listen, start

from design_azure_cloud_architecture.crews.analyze_requirements_crew.analyze_requirements_crew import AnalyzeRequirementsCrew

from design_azure_cloud_architecture.types import IntegratedRequirements

class DesignAzureCloudArchitectureState(BaseModel):
    description: str = Field(default="", description="Description of the system to be designed")
    requirements: Optional[IntegratedRequirements] = Field(default=None, description=" Extracted functional and non-functional requirements from the description")
  
class DesignAzureCloudArchitectureFlow(Flow[DesignAzureCloudArchitectureState]):
    """Flow for designing an Azure cloud architecture."""

    @start()
    def get_user_input(self):
        """Get input from user on what they want to design."""
        print("\n=== Create Your Description ===")

        description = """
            A simple account management system for a trading simulation platform.
            The system should allow users to create an account, deposit funds, and withdraw funds.
            The system should allow users to record that they have bought or sold shares, providing a quantity.
            The system should calculate the total value of the user's portfolio, and the profit or loss from the initial deposit.
            The system should be able to report the holdings of the user at any point in time.
            The system should be able to report the profit or loss of the user at any point in time.
            The system should be able to list the transactions that the user has made over time.
            The system should prevent the user from withdrawing funds that would leave them with a negative balance, or
            from buying more shares than they can afford, or selling shares that they don't have.
            """
        self.state.description = description
        
        return self.state

    @listen(get_user_input)
    def analyze_requirements(self):
        print("Analyzing requirements")
        output = (
            AnalyzeRequirementsCrew()
            .crew()
            .kickoff(inputs={"description": self.state.description})
        )

        self.state.requirements = output

        print("Requirements analyzed:", output.raw)
        
        return self.state.requirements 
    
    @listen(analyze_requirements)
    def design_architecture(self):
        print("Designing architecture based on requirements")
        # Placeholder for architecture design logic
        architecture_design = f"Designed architecture for: {self.state.requirements}"
        print(architecture_design)
    
def kickoff():
    flow = DesignAzureCloudArchitectureFlow()
    flow.kickoff()

def plot():
    flow = DesignAzureCloudArchitectureFlow()
    flow.plot()

if __name__ == "__main__":
    kickoff()
