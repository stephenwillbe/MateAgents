import os
import yaml
from pathlib import Path
from typing import Dict, Optional
from ..models.template import Template


class TemplateLoader:
    """Load and manage agent generation templates."""

    def __init__(self, templates_dir: Optional[str] = None):
        self.templates_dir = templates_dir or os.path.join(
            os.path.dirname(os.path.dirname(__file__)), 'templates'
        )
        self.templates: Dict[str, Template] = {}
        self._load_templates()

    def _load_templates(self) -> None:
        """Load all templates from the templates directory."""
        templates_path = Path(self.templates_dir)
        if not templates_path.exists():
            return

        for template_file in templates_path.glob("*.yaml"):
            try:
                with open(template_file, 'r', encoding='utf-8') as f:
                    template_data = yaml.safe_load(f)

                template = Template(**template_data)
                self.templates[template.config.template_name] = template

            except Exception as e:
                print(f"Warning: Failed to load template {template_file}: {e}")

    def get_template(self, template_name: str) -> Optional[Template]:
        """Get a template by name."""
        return self.templates.get(template_name)

    def list_templates(self) -> Dict[str, str]:
        """List all available templates."""
        return {
            name: template.config.description
            for name, template in self.templates.items()
        }