from typing import List

from pydantic import BaseModel, Field

class Requirement(BaseModel): 
    """A requirement for creating an Azure cloud architecture"""

    id: str  = Field(description="Unique identifier for the requirement")
    description: str = Field(description="Detailed description of the requirement")

class FunctionalRequirement(BaseModel):
    """Functional requirement for creating an Azure cloud architecture"""

    requirement: Requirement = Field(description="Functional requirements")
    category: str = Field(description="Category of the functional requirement e.g,b Reporting, Funds Management, User Management etc.")
    priority: str = Field(description="Priority level of the requirement, e.g., High, Medium, Low")

class NonFunctionalRequirement(BaseModel):
    """Functional requirement for creating an Azure cloud architecture"""

    requirement: Requirement = Field(description="Functional requirements")
    category: str = Field(description="Category of the functional requirement e.g,b Reporting, Funds Management, User Management etc.")
    priority: str = Field(description="Priority level of the requirement, e.g., High, Medium, Low")

class IntegratedRequirements(BaseModel):
    """Integrated requirements for creating an Azure cloud architecture"""

    functional_requirements: List[FunctionalRequirement] = Field(description="List of functional requirements")
    non_functional_requirements: List[NonFunctionalRequirement] = Field(description="List of non-functional requirements")  
    summary: str = Field(description="Summary of the integrated requirements")
