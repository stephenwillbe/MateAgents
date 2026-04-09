"""
Core data models for Claude directory generation.

This module contains the primary models for the Meta-Agent Factory
Claude directory generation functionality.
"""
from pathlib import Path
from typing import List, Optional
from enum import Enum
from pydantic import BaseModel, Field, validator
import re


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
        if len(v) > 50:
            raise ValueError('Skill name must be 50 characters or less')
        return v


class ClaudeDirectorySpec(BaseModel):
    """Complete specification for Claude directory generation."""
    template_type: ClaudeTemplateType = Field(..., description="Type of directory structure")
    application_name: str = Field(..., description="Name of the application")
    description: str = Field(..., description="Application description")
    required_skills: List[SkillSpec] = Field(default_factory=list, description="Skills to include")
    features: List[str] = Field(default_factory=list, description="Required features")
    output_dir: Path = Field(Path("./"), description="Output directory path")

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
    generation_time_seconds: float = Field(0.0, description="Total generation time in seconds")
    total_files_generated: int = Field(0, description="Total number of files generated")
    total_directories_created: int = Field(0, description="Total number of directories created")
    total_bytes_written: int = Field(0, description="Total bytes written to disk")