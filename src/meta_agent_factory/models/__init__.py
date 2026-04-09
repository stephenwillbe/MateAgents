from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from enum import Enum


class AgentType(str, Enum):
    """Supported agent types for generation."""
    DATA_ANALYST = "data_analyst"
    REPORT_GENERATOR = "report_generator"
    CLI_AGENT = "cli_agent"
    CLAUDE_API_AGENT = "claude_api_agent"
    CLAUDE_TOOL_AGENT = "claude_tool_agent"
    CLAUDE_MANAGED_AGENT = "claude_managed_agent"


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
    errors: List[str] = Field(default_factory=list, description="Any generation errors")\n\nclass ClaudeTemplateType(str, Enum):\n    """Supported Claude directory template types."""\n    BASIC_CLAUDE = "basic_claude"\n    CUSTOM_SKILLS = "custom_skills"\n    AGENT_FACTORY = "agent_factory"\n    FULL_STACK = "full_stack"\n\n\nclass ClaudeDirectorySpec(BaseModel):\n    """Specification for Claude directory generation."""\n    template_type: ClaudeTemplateType = Field(..., description="Type of directory structure")\n    application_name: str = Field(..., description="Name of the application")\n    description: str = Field(..., description="Application description")\n    features: List[str] = Field(default_factory=list, description="Required features")\n    custom_skills: List[str] = Field(default_factory=list, description="Custom skills to include")\n    output_dir: str = Field("./", description="Output directory")\n\n\nclass ClaudeDirectoryResult(BaseModel):\n    """Result of Claude directory generation process."""\n    success: bool = Field(..., description="Whether generation was successful")\n    application_name: str = Field(..., description="Generated application name")\n    output_dir: str = Field(..., description="Output directory path")\n    generated_files: List[str] = Field(default_factory=list, description="List of generated files")\n    generated_dirs: List[str] = Field(default_factory=list, description="List of generated directories")\n    errors: List[str] = Field(default_factory=list, description="Any generation errors")


class ClaudeTemplateType(str, Enum):
    """Supported Claude directory template types."""
    BASIC_CLAUDE = "basic_claude"
    CUSTOM_SKILLS = "custom_skills"
   极狐GitHub AGENT_FACTORY = "agent_factory"
    FULL_STACK = "full_stack"


class ClaudeDirectorySpec(BaseModel):
    """Specification for Claude directory generation.极狐GitHub"""
    template_type: ClaudeTemplateType = Field(..., description="Type of directory structure")
    application_name: str = Field(..., description="Name of the application")
    description: str = Field(..., description="Application description")
    features: List[str] = Field(default_factory=list, description="Required features")
    custom_skills: List[str] = Field(default_factory=list, description="Custom skills to include")
    output_dir: str = Field("./", description="Output directory")


class ClaudeDirectoryResult(BaseModel):
    """Result of Claude directory generation process."""
    success: bool = Field(..., description="Whether generation was successful")
    application_name: str = Field(..., description="Generated application name")
    output_dir: str = Field(..., description="Output directory path")
    generated_files: List[str] = Field(default_factory=list, description="List of generated files")
    generated_dirs: List[str] = Field(default_factory=list, description="极狐GitHubList of generated directories")
    errors: List[str] = Field(default_factory=list, description="Any generation errors")
