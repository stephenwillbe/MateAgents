import jinja2
from typing import Optional
from pathlib import Path

from ..models import AgentSpecification, GenerationResult
from ..models.template import Template
from ..utils.template_loader import TemplateLoader


class AgentGenerator:
    """Core agent generation engine."""

    def __init__(self, templates_dir: Optional[str] = None):
        self.template_loader = TemplateLoader(templates_dir)
        self.jinja_env = jinja2.Environment(
            loader=jinja2.FileSystemLoader('.'),
            trim_blocks=True,
            lstrip_blocks=True,
            keep_trailing_newline=True
        )

    def generate_agent(self, spec: AgentSpecification) -> GenerationResult:
        """Generate an agent from specification."""
        try:
            # Get appropriate template
            template_name = self._get_template_name(spec.agent_type)
            template = self.template_loader.get_template(template_name)

            if not template:
                return GenerationResult(
                    success=False,
                    agent_name=spec.name,
                    source_code="",
                    documentation="",
                    dependencies=[],
                    errors=[f"No template found for agent type: {spec.agent_type}"]
                )

            # Prepare template context
            context = self._prepare_context(spec)

            # Generate source code
            source_code = self._render_template(template.source_template, context)

            # Generate documentation
            documentation = self._render_template(template.docs_template, context)

            # Generate requirements
            requirements_content = self._render_template(template.requirements_template, context)

            return GenerationResult(
                success=True,
                agent_name=spec.name,
                source_code=source_code,
                documentation=documentation,
                dependencies=spec.dependencies,
                errors=[]
            )

        except Exception as e:
            return GenerationResult(
                success=False,
                agent_name=spec.name,
                source_code="",
                documentation="",
                dependencies=[],
                errors=[f"Generation failed: {str(e)}"]
            )

    def _get_template_name(self, agent_type) -> str:
        """Map agent type to template name."""
        return f"{agent_type.value}_template"

    def _prepare_context(self, spec: AgentSpecification) -> dict:
        """Prepare template context from specification."""
        return {
            "agent_name": spec.name,
            "agent_description": spec.description,
            "requirements": spec.requirements,
            "dependencies": spec.dependencies,
            "output_formats": spec.output_formats,
            "agent_type": spec.agent_type.value
        }

    def _render_template(self, template_content: str, context: dict) -> str:
        """Render a Jinja2 template with context."""
        template = self.jinja_env.from_string(template_content)
        return template.render(context)