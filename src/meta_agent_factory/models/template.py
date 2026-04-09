from pydantic import BaseModel, Field
from typing import Dict, Any
from ..models import AgentType


class TemplateConfig(BaseModel):
    """Configuration for agent templates."""
    template_name: str = Field(..., description="Template identifier")
    agent_type: AgentType = Field(..., description="Agent type this template produces")
    description: str = Field(..., description="Template description")
    required_fields: Dict[str, str] = Field(default_factory=dict, description="Required template fields")
    default_values: Dict[str, Any] = Field(default_factory=dict, description="Default field values")


class Template(BaseModel):
    """Complete template definition with content."""
    config: TemplateConfig = Field(..., description="Template configuration")
    source_template: str = Field(..., description="Jinja2 template for source code")
    docs_template: str = Field(..., description="Jinja2 template for documentation")
    requirements_template: str = Field(..., description="Jinja2 template for requirements")