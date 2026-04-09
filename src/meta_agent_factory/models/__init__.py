from pydantic import BaseModel, Field, validator, HttpUrl, DirectoryPath
from typing import List, Dict, Optional, Set
from enum import Enum
from pathlib import Path
import re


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
    errors: List[str] = Field(default_factory=list, description="Any generation errors")


class ClaudeTemplateType(str, Enum):
    """Supported Claude directory template types."""
    BASIC_CLAUDE = "basic_claude"
    CUSTOM_SKILLS = "custom_skills"
    AGENT_FACTORY = "agent_factory"
    FULL_STACK = "full_stack"


class SkillType(str, Enum):
    """Types of skills that can be included."""
    STANDARD = "standard"  # From skills repository
    CUSTOM = "custom"      # User-provided custom skills


class SkillSpec(BaseModel):
    """Specification for a skill to include."""
    name: str = Field(..., description="Skill name")
    skill_type: SkillType = Field(..., description="Type of skill")
    path: Optional[str] = Field(None, description="Path to custom skill (if custom)")

    @validator('name')
    def validate_skill_name(cls, v):
        """Validate skill name format."""
        if not re.match(r'^[a-z0-9_-]+$', v):
            raise ValueError('Skill name must contain only lowercase letters, numbers, hyphens, and underscores')
        return v


class ClaudeConfig(BaseModel):
    """Configuration for Claude SDK integration."""
    model: str = Field("claude-3-opus-20240229", description="Claude model to use")
    temperature: float = Field(0.7, ge=0.0, le=1.0, description="Temperature for generation")
    max_tokens: int = Field(4000, ge=100, le=4096, description="Maximum tokens to generate")
    api_key: Optional[str] = Field(None, description="Claude API key (if using cloud)")
    local_mode: bool = Field(True, description="Use local Claude instance")


class ProjectFeature(str, Enum):
    """Supported project features."""
    WEB_API = "web_api"
    DATABASE_INTEGRATION = "database_integration"
    AUTHENTICATION = "authentication"
    SCHEDULING = "scheduling"
    FILE_STORAGE = "file_storage"
    CACHING = "caching"
    LOGGING = "logging"
    MONITORING = "monitoring"


class ClaudeDirectorySpec(BaseModel):
    """Complete specification for Claude directory generation."""
    template_type: ClaudeTemplateType = Field(..., description="Type of directory structure")
    application_name: str = Field(..., description="Name of the application")
    description: str = Field(..., description="Application description")
    required_skills: List[SkillSpec] = Field(default_factory=list, description="Skills to include")
    features: List[ProjectFeature] = Field(default_factory=list, description="Required features")
    claude_config: ClaudeConfig = Field(default_factory=ClaudeConfig, description="Claude generation configuration")
    output_dir: DirectoryPath = Field(Path("./"), description="Output directory path")

    @validator('application_name')
    def validate_application_name(cls, v):
        """Validate application name format."""
        if not re.match(r'^[a-zA-Z0-9_-]+$', v):
            raise ValueError('Application name must contain only letters, numbers, hyphens, and underscores')
        if len(v) > 50:
            raise ValueError('Application name must be 50 characters or less')
        return v

    @validator('description')
    def validate_description(cls, v):
        """Validate description length."""
        if len(v) > 500:
            raise ValueError('Description must be 500 characters or less')
        return v


class GeneratedFile(BaseModel):
    """Information about a generated file."""
    path: Path = Field(..., description="File path relative to output directory")
    content: str = Field(..., description="File content")
    template_used: Optional[str] = Field(None, description="Template used for generation")
    size_bytes: int = Field(..., description="File size in bytes")


class GeneratedDirectory(BaseModel):
    """Information about a generated directory."""
    path: Path = Field(..., description="Directory path relative to output directory")
    purpose: str = Field(..., description="Directory purpose/description")


class ClaudeDirectoryResult(BaseModel):
    """Result of Claude directory generation process."""
    success: bool = Field(..., description="Whether generation was successful")
    application_name: str = Field(..., description="Generated application name")
    output_dir: Path = Field(..., description="Output directory path")
    generated_files: List[GeneratedFile] = Field(default_factory=list, description="List of generated files")
    generated_dirs: List[GeneratedDirectory] = Field(default_factory=list, description="List of generated directories")
    skills_included: List[str] = Field(default_factory=list, description="Skills that were included")
    warnings: List[str] = Field(default_factory=list, description="Any generation warnings")
    errors: List[str] = Field(default_factory=list, description="Any generation errors")
    generation_time_seconds: float = Field(..., description="Total generation time in seconds")


class InputConfig(BaseModel):
    """Configuration input format for CLI and config files."""
    project_name: str = Field(..., description="Project name")
    project_description: str = Field(..., description="Project description")
    template_type: str = Field("basic_claude", description="Template type")
    standard_skills: List[str] = Field(default_factory=list, description="Standard skills to include")
    custom_skills: List[Dict[str, str]] = Field(default_factory=list, description="Custom skills")
    features: List[str] = Field(default_factory=list, description="Project features")
    output_directory: str = Field("./", description="Output directory")
    claude_model: str = Field("claude-3-opus-20240229", description="Claude model")
    claude_temperature: float = Field(0.7, description="Generation temperature")
    claude_max_tokens: int = Field(4000, description="Max tokens to generate")