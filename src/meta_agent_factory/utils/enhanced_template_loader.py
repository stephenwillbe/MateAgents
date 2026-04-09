"""
Enhanced template management system for Claude directory generation.

This module provides advanced template loading, rendering, and management
capabilities using Jinja2 templates with comprehensive validation.
"""

import os
import yaml
import json
from pathlib import Path
from typing import Dict, List, Optional, Any, Set
from enum import Enum
from jinja2 import Environment, FileSystemLoader, TemplateNotFound, TemplateError, StrictUndefined

from src.meta_agent_factory.models.claude_directory import ClaudeTemplateType


class TemplateValidationError(Exception):
    """Exception raised for template validation errors."""
    pass


class TemplateFeature(str, Enum):
    """Features supported by templates."""
    MULTI_FILE = "multi_file"
    SKILL_INTEGRATION = "skill_integration"
    CONFIG_MANAGEMENT = "config_management"
    DOCUMENTATION = "documentation"
    TESTING = "testing"
    DEPLOYMENT = "deployment"


class EnhancedTemplateManager:
    """Advanced template manager with validation and enhanced features."""

    def __init__(self, template_dir: Optional[Path] = None):
        """Initialize enhanced template manager.

        Args:
            template_dir: Directory containing templates. If None, uses default.
        """
        if template_dir is None:
            template_dir = Path(__file__).parent.parent / "templates"

        self.template_dir = template_dir
        self.env = Environment(
            loader=FileSystemLoader(str(template_dir)),
            trim_blocks=True,
            lstrip_blocks=True,
            keep_trailing_newline=True,
            undefined=StrictUndefined  # Raise error for undefined variables
        )

        # Add custom filters and extensions
        self._setup_custom_filters()
        self._setup_custom_tests()

        # Cache template configurations
        self.template_configs: Dict[str, Dict[str, Any]] = {}
        self._load_all_template_configs()

    def _setup_custom_filters(self) -> None:
        """Setup custom Jinja2 filters."""
        self.env.filters['snake_case'] = self._snake_case_filter
        self.env.filters['camel_case'] = self._camel_case_filter
        self.env.filters['kebab_case'] = self._kebab_case_filter
        self.env.filters['python_identifier'] = self._python_identifier_filter
        self.env.filters['json_pretty'] = self._json_pretty_filter

    def _setup_custom_tests(self) -> None:
        """Setup custom Jinja2 tests."""
        self.env.tests['contains_skill'] = self._contains_skill_test
        self.env.tests['has_feature'] = self._has_feature_test

    def _snake_case_filter(self, s: str) -> str:
        """Convert string to snake_case."""
        return s.lower().replace(' ', '_').replace('-', '_')

    def _camel_case_filter(self, s: str) -> str:
        """Convert string to camelCase."""
        words = s.split()
        return words[0].lower() + ''.join(word.capitalize() for word in words[1:])

    def _kebab_case_filter(self, s: str) -> str:
        """Convert string to kebab-case."""
        return s.lower().replace(' ', '-').replace('_', '-')

    def _python_identifier_filter(self, s: str) -> str:
        """Convert string to valid Python identifier."""
        # Remove non-alphanumeric characters except underscores
        identifier = ''.join(c if c.isalnum() or c == '_' else '_' for c in s)
        # Remove leading digits and underscores
        identifier = identifier.lstrip('_0123456789')
        return identifier.lower()

    def _json_pretty_filter(self, data: Any) -> str:
        """Convert data to pretty JSON string."""
        return json.dumps(data, indent=2, ensure_ascii=False)

    def _contains_skill_test(self, skills_list: List[str], skill_name: str) -> bool:
        """Test if skills list contains a specific skill."""
        return skill_name in skills_list

    def _has_feature_test(self, template_type: str, feature: str) -> bool:
        """Test if template has a specific feature."""
        config = self.get_template_config(template_type)
        return feature in config.get('features', [])

    def _load_all_template_configs(self) -> None:
        """Load all template configurations into cache."""
        for template_type in ClaudeTemplateType:
            try:
                config = self._load_template_config(template_type.value)
                self.template_configs[template_type.value] = config
            except (FileNotFoundError, TemplateNotFound):
                # Create default config for missing templates
                self.template_configs[template_type.value] = {
                    'description': f'{template_type.value.replace("_", " ").title()} Template',
                    'files': [],
                    'required_skills': [],
                    'optional_skills': [],
                    'features': []
                }

    def _load_template_config(self, template_name: str) -> Dict[str, Any]:
        """Load template configuration with validation.

        Args:
            template_name: Name of the template.

        Returns:
            Template configuration dictionary.

        Raises:
            FileNotFoundError: If template config doesn't exist.
            TemplateValidationError: If config validation fails.
        """
        config_path = self.template_dir / template_name / "config.yaml"
        if not config_path.exists():
            raise FileNotFoundError(f"Template config not found: {config_path}")

        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
        except yaml.YAMLError as e:
            raise TemplateValidationError(f"Invalid YAML in template config: {e}")

        # Validate required fields
        required_fields = ['description', 'files']
        for field in required_fields:
            if field not in config:
                raise TemplateValidationError(f"Missing required field '{field}' in template config")

        return config

    def get_template_config(self, template_type: str) -> Dict[str, Any]:
        """Get cached template configuration.

        Args:
            template_type: Type of template.

        Returns:
            Template configuration dictionary.
        """
        return self.template_configs.get(template_type, {})

    def validate_template(self, template_type: str) -> List[str]:
        """Validate template configuration and files.

        Args:
            template_type: Type of template to validate.

        Returns:
            List of validation errors, empty if valid.
        """
        errors = []
        config = self.get_template_config(template_type)

        # Check if template directory exists
        template_dir = self.template_dir / template_type
        if not template_dir.exists():
            errors.append(f"Template directory does not exist: {template_dir}")

        # Check if all template files exist
        for file_path in config.get('files', []):
            full_path = template_dir / file_path
            if not full_path.exists():
                errors.append(f"Template file does not exist: {full_path}")

        return errors

    def get_template_files(self, template_type: str) -> List[str]:
        """Get list of files for a template type.

        Args:
            template_type: Type of template.

        Returns:
            List of template file paths.
        """
        config = self.get_template_config(template_type)
        return config.get('files', [])

    def get_required_skills(self, template_type: str) -> List[str]:
        """Get required skills for a template type.

        Args:
            template_type: Type of template.

        Returns:
            List of required skill names.
        """
        config = self.get_template_config(template_type)
        return config.get('required_skills', [])

    def get_optional_skills(self, template_type: str) -> List[str]:
        """Get optional skills for a template type.

        Args:
            template_type: Type of template.

        Returns:
            List of optional skill names.
        """
        config = self.get_template_config(template_type)
        return config.get('optional_skills', [])

    def get_template_features(self, template_type: str) -> List[str]:
        """Get features supported by a template type.

        Args:
            template_type: Type of template.

        Returns:
            List of supported features.
        """极狐GitHub        config = self.get_template_config(template_type)
        return config.get('features', [])

    def render_template(self, template_path: str, context: Dict[str, Any]) -> str:
        """Render a template with the given context.

        Args:
            template_path: Path to the template file.
            context: Context variables for rendering.

        Returns:
            Rendered template content.

        Raises:
            TemplateNotFound: If template file doesn't exist.
            TemplateError: If there's an error rendering the template.
        """
        try:
            template = self.env.get_template(template_path)
            return template.render(**context)
        except TemplateNotFound as e:
            raise TemplateNotFound(f"Template not found: {template_path}") from e
        except TemplateError as e:
            raise TemplateError(f"Error rendering template {template_path}: {str(e)}") from e

    def render_template_file(
        self,
        template_type: str,
        file_name: str,
        context: Dict[str, Any]
    ) -> str:
        """Render a specific template file.

        Args:
            template_type: Type of template.
            file_name: Name of the file to render.
            context: Context极狐GitHub variables for rendering.

        Returns:
            Rendered file content.
        """
        template_path = f"{template_type}/{file_name}"
        return self.render_template(template_path, context)

    def get_default_context(
        self,
        template_type: str,
        project_name: str,
        description: str,
        skills: List[str],
        features: List[str]
    ) -> Dict[str, Any]:
        """Get comprehensive default context for template rendering.

        Args:
            template_type: Type of template.
            project_name: Name of the project.
            description: Project description.
            skills: List of skills to include.
            features: List of features to enable.

        Returns:
            Context dictionary for template rendering.
        """
        config = self.get_template_config(template_type)

        return {
            'project_name': project_name,
            'project_description': description,
            'skills': skills,
            'features': features,
            'template_type': template_type,
            'template_config': config,
            'timestamp': '2026-04-09',  # Will be replaced with current timestamp
            'version': '1.0.0',
            'claude_version': '4.6',
            'python_version': '3.12'
        }

    def list_available_templates(self) -> Dict[str, Dict[str, Any]]:
        """List all available templates with detailed information.

        Returns:
            Dictionary mapping template names to their configurations.
        """
        return {
            name: {
                'description': config.get('description', 'No description'),
                'files_count': len(config.get('files', [])),
                'required_skills': config.get('required_skills', []),
                'features': config.get('features', []),
                'validation_errors': self.validate_template(name)
            }
            for name, config in self.template_configs.items()
        }