"""
Enhanced data models for Claude directory generation.

This module extends the core models with enhanced validation, additional fields,
and comprehensive support for the new Meta-Agent Factory requirements.
"""

from pydantic import BaseModel, Field, validator, DirectoryPath, FilePath
from typing import List, Dict, Optional, Set
from enum import Enum
from pathlib import Path
import re


class GenerationMode(str, Enum):
    """Modes for Claude generation."""
    LOCAL = "local"      # Use local Claude instance
    CLOUD = "cloud"      # Use cloud Claude API
    HYBRID = "hybrid"    # Fallback from local to cloud


class SkillCategory(str, Enum):
    """Categories for standard skills."""
    DATA_ANALYSIS = "data-analysis"
    VISUALIZATION = "visualization"
    DOCUMENTATION = "documentation"
    WEB = "web"
    AUTOMATION = "automation"
    DEVELOPMENT = "development"
    TESTING = "testing"
    DEPLOYMENT = "deployment"


class SkillDependency(BaseModel):
    """Dependency information for a skill."""
    name: str = Field(..., description="Dependency name")
    version: Optional[str] = Field(None, description="Version constraint")
    required: bool = Field(True, description="Whether dependency is required")


class EnhancedSkillSpec(BaseModel):
    """Enhanced skill specification with metadata and validation."""
    name: str = Field(..., description="Skill name")
    category: Optional[SkillCategory] = Field(None, description="Skill category")
    description: Optional[str] = Field(None, description="Skill description")
    dependencies: List[SkillDependency] = Field(default_factory=list, description="Skill dependencies")
    compatible_with: List[str] = Field(default_factory=list, description="Compatible template types")

    @validator('name')
    def validate_skill_name(cls, v):
        """Validate skill name follows naming conventions."""
        if not re.match(r'^[a-z0-9_-]+$', v):
            raise ValueError('Skill name must contain only lowercase letters, numbers, hyphens, and underscores')
        if len(v) > 50:
            raise ValueError('Skill name must be 50 characters or less')
        return v


class TemplateConfiguration(BaseModel):
    """Configuration for template selection and rendering."""
    template_type: str = Field(..., description="Template type identifier")
    variables: Dict[str, str] = Field(default_factory=dict, description="Template variables")
    required_skills: List[str] = Field(default_factory=list, description="Required skills for this template")
    optional_skills: List[str] = Field(default_factory=list, description="Optional skills for this template")


class GenerationStatistics(BaseModel):
    """Statistics about the generation process."""
    total_files_generated: int = Field(0, description="Total files generated")
    total_directories_created: int = Field(0, description="Total directories created")
    total_bytes_written: int = Field(0, description="Total bytes written")
    claude_api_calls: int = Field(0, description="Number of Claude API calls")
    generation_time_seconds: float = Field(0.0, description="Total generation time")
    average_file_size_bytes: float = Field(0.0, description="Average file size")


class ValidationResult(BaseModel):
    """Result of validation checks."""
    passed: bool = Field(..., description="Whether validation passed")
    checks_performed: int = Field(0, description="Number of checks performed")
    errors_found: int = Field(0, description="Number of errors found")
    warnings: List[str] = Field(default_factory=list, description="Validation warnings")
    errors: List[str] = Field(default_factory=list, description="Validation errors")
    suggestions: List[str] = Field(default_factory=list, description="Improvement suggestions")


class ProjectStructure(BaseModel):
    """Complete project structure definition."""
    root_directory: DirectoryPath = Field(..., description="Project root directory")
    directories: List[DirectoryPath] = Field(default_factory=list, description="All directories in project")
    files: List[FilePath] = Field(default_factory=list, description="All files in project")
    skill_directories: List[DirectoryPath] = Field(default_factory=list, description="Skill directories")
    config_files: List[FilePath] = Field(default_factory=list, description="Configuration files")
    source_files: List[FilePath] = Field(default_factory=list, description="Source code files")
    documentation_files: List[FilePath] = Field(default_factory=list, description="Documentation files")


class ClaudeAPIConfig(BaseModel):
    """Configuration for Claude API access."""
    api_key: Optional[str] = Field(None, description="API key for cloud access")
    base_url: str = Field("https://api.anthropic.com", description="API base URL")
    timeout: int = Field(30, description="Request timeout in seconds")
    max_retries: int = Field(3, description="Maximum retry attempts")
    retry_delay: float = Field(1.0, description="Delay between retries in seconds")


class GenerationRequest(BaseModel):
    """Complete generation request with all parameters."""
    project_name: str = Field(..., description="Project name")
    project_description: str = Field(..., description="Project description")
    template_type: str = Field(..., description="Template type")
    standard_skills: List[str] = Field(default_factory=list, description="Standard skills to include")
    custom_skills: List[Dict[str, str]] = Field(default_factory=list, description="Custom skills")
    features: List[str] = Field(default_factory=list, description="Project features")
    output_directory: DirectoryPath = Field(Path("./"), description="Output directory")
    claude_config: Dict[str, any] = Field(default_factory=dict, description="Claude configuration")
    validation_level: str = Field("standard", description="Validation strictness level")
    generation_mode: GenerationMode = Field(GenerationMode.LOCAL, description="Generation mode")


class EnhancedGenerationResult(BaseModel):
    """Enhanced generation result with detailed information."""
    success: bool = Field(..., description="Whether generation was successful")
    project_name: str = Field(..., description="Generated project name")
    output_directory: DirectoryPath = Field(..., description="Output directory path")
    generated_files: List[Dict[str, str]] = Field(default_factory=list, description="Generated files")
    generated_directories: List[Dict[str, str]] = Field(default_factory=list, description="Generated directories")
    included_skills: List[str] = Field(default_factory=list, description="Skills included")
    statistics: GenerationStatistics = Field(default_factory=GenerationStatistics, description="Generation statistics")
    validation: ValidationResult = Field(default_factory=ValidationResult, description="Validation results")
    warnings: List[str] = Field(default_factory=list, description="Generation warnings")
    errors: List[str] = Field(default_factory=list, description="Generation errors")
    suggestions: List[str] = Field(default_factory=list, description="Improvement suggestions")
    next_steps: List[str] = Field(default_factory=list, description="Recommended next steps")