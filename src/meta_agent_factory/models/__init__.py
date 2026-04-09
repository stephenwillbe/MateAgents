from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from enum import Enum


class AgentType(str, Enum):
    """Supported agent types for generation."""
    DATA_ANALYST = "data_analyst"
    REPORT_GENERATOR = "report_generator"
    CLI_AGENT = "cli_agent"


class Requirement(BaseModel):
    """Individual requirement specification."""
    name: str = Field(..., description="Requirement name")
    description: str = Field(..., description="Requirement description")
    priority: int = Field(1, description="Priority level (1-5)")


class AgentSpecification(BaseModel):
    """Complete specification for agent generation."""
    agent_type: AgentType = Field(..., description="Type of agent to generate")
    name: str = Field(..., description="Agent name")
    description: str = Field(..., description="Agent description")
    requirements: List[Requirement] = Field(default_factory=list, description="Agent requirements")
    dependencies: List[str] = Field(default_factory=list, description="Python dependencies")
    output_formats: List[str] = Field(default_factory=list, description="Output formats supported")


class GenerationResult(BaseModel):
    """Result of agent generation process."""
    success: bool = Field(..., description="Whether generation was successful")
    agent_name: str = Field(..., description="Generated agent name")
    source_code: str = Field(..., description="Generated Python source code")
    documentation: str = Field(..., description="Usage documentation")
    dependencies: List[str] = Field(default_factory=list, description="Required dependencies")
    errors: List[str] = Field(default_factory=list, description="Any generation errors")