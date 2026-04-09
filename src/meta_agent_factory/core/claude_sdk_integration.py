"""
Claude SDK integration for intelligent code generation.

This module provides integration with the Claude API/SDK for intelligent
generation of Claude project files and components.
"""

import os
import time
from typing import Dict, List, Optional, Any
from pathlib import Path
import anthropic
from anthropic import Anthropic, APIStatusError, APIConnectionError, APITimeoutError

from src.meta_agent_factory.models.claude_directory import ClaudeDirectorySpec, ClaudeDirectoryResult
from src.meta_agent_factory.models.enhanced_models import ClaudeAPIConfig, GenerationRequest


class ClaudeGenerationError(Exception):
    """Exception raised for Claude generation errors."""
    pass


class ClaudeSDKClient:
    """Client for interacting with Claude API/SDK."""

    def __init__(self, config: Optional[ClaudeAPIConfig] = None):
        """Initialize Claude SDK client.

        Args:
            config: Configuration for Claude API access.
        """
        self.config = config or ClaudeAPIConfig()
        self.client = None
        self._initialize_client()

    def _initialize_client(self) -> None:
        """Initialize the Anthropic client."""
        try:
            self.client = Anthropic(
                api_key=self.config.api_key or os.getenv('CLAUDE_API_KEY'),
                base_url=self.config.base_url,
                timeout=self.config.timeout,
                max_retries=self.config.max_retries
            )
        except Exception as e:
            raise ClaudeGenerationError(f"Failed to initialize Claude client: {e}")

    def generate_with_retry(self, prompt: str, max_tokens: int = 4000, temperature: float = 0.7) -> str:
        """Generate content with retry logic.

        Args:
            prompt: The prompt to send to Claude.
            max_tokens: Maximum tokens to generate.
            temperature: Temperature for generation.

        Returns:
            Generated content.

        Raises:
            ClaudeGenerationError: If generation fails after retries.
        """
        for attempt in range(self.config.max_retries + 1):
            try:
                return self._generate_content(prompt, max_tokens, temperature)
            except (APIConnectionError, APITimeoutError) as e:
                if attempt == self.config.max_retries:
                    raise ClaudeGenerationError(
                        f"Claude API failed after {self.config.max_retries} retries: {e}"
                    )
                time.sleep(self.config.retry_delay * (attempt + 1))
            except APIStatusError as e:
                raise ClaudeGenerationError(f"Claude API error: {e}")
            except Exception as e:
                raise ClaudeGenerationError(f"Unexpected error during generation: {e}")

        raise ClaudeGenerationError("Max retries exceeded")

    def _generate_content(self, prompt: str, max_tokens: int, temperature: float) -> str:
        """Generate content using Claude API.

        Args:
            prompt: The prompt to send to Claude.
            max_tokens: Maximum tokens to generate.
            temperature: Temperature for generation.

        Returns:
            Generated content.
        """
        response = self.client.messages.create(
            model="claude-3-opus-20240229",
            max_tokens=max_tokens,
            temperature=temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        if response.content and len(response.content) > 0:
            return response.content[0].text
        else:
            raise ClaudeGenerationError("Empty response from Claude API")

    def validate_api_connection(self) -> bool:
        """Validate that the API connection works.

        Returns:
            True if connection is valid, False otherwise.
        """
        try:
            # Simple test prompt to validate connection
            test_prompt = "Please respond with 'OK' if you can hear me."
            response = self.generate_with_retry(test_prompt, max_tokens=10)
            return "OK" in response.strip()
        except ClaudeGenerationError:
            return False


class IntelligentGenerator:
    """Intelligent generator using Claude SDK for file content generation."""

    def __init__(self, sdk_client: Optional[ClaudeSDKClient] = None):
        """Initialize intelligent generator.

        Args:
            sdk_client: Pre-configured SDK client. If None, creates default.
        """
        self.sdk_client = sdk_client or ClaudeSDKClient()
        self.prompt_templates = self._load_prompt_templates()

    def _load_prompt_templates(self) -> Dict[str, str]:
        """Load prompt templates for different file types.

        Returns:
            Dictionary of prompt templates.
        """
        return {
            "claude_md": self._get_claude_md_prompt(),
            "agents_md": self._get_agents_md_prompt(),
            "readme_md": self._get_readme_md_prompt(),
            "python_code": self._get_python_code_prompt(),
            "config_json": self._get_config_json_prompt(),
            "requirements_txt": self._get_requirements_prompt(),
            "test_code": self._get_test_code_prompt()
        }

    def _get_claude_md_prompt(self) -> str:
        """Get prompt template for CLAUDE.md generation."""
        return """
Generate a comprehensive CLAUDE.md file for a {project_type} project named "{project_name}".

Project description: {project_description}

Include these sections:
1. Project Overview
2. Core Framework Architecture
3. Development Workflows
4. Quality Assurance & Security
5. Deployment & Distribution
6. Common Development Commands
7. Best Practices
8. References

Make it professional, comprehensive, and follow standard Claude documentation patterns.
Include appropriate code examples and configuration snippets.
"""

    def _get_agents_md_prompt(self) -> str:
        """Get prompt template for AGENTS.md generation."""
        return """
Generate an AGENTS.md file for project "{project_name}".

Include:
1. Agent Overview and capabilities
2. Skill inventory with descriptions
3. Workflow definitions
4. Configuration reference
5. API documentation
6. Troubleshooting guide
7. Performance optimization tips
8. Security considerations

Make it detailed and practical for developers.
"""

    def _get_readme_md_prompt(self) -> str:
        """Get prompt template for README.md generation."""
        return """
Generate a README.md file for project "{project_name}".

Description: {project_description}

Include:
1. Project overview and features
2. Quick start instructions
3. Installation guide
4. Usage examples
5. Configuration options
6. Development guidelines
7. Deployment instructions
8. Support information

Make it user-friendly and comprehensive.
"""

    def _get_python_code_prompt(self) -> str:
        """Get prompt template for Python code generation."""
        return """
Generate Python code for {component_name} in project "{project_name}".

Requirements:
{requirements}

Generate clean, well-documented Python code following best practices:
- Use type hints
- Add docstrings
- Include error handling
- Follow PEP 8 style
- Use appropriate design patterns

Include necessary imports and class/method structure.
"""

    def _get_config_json_prompt(self) -> str:
        """Get prompt template for JSON configuration generation."""
        return """
Generate JSON configuration for {config_type} in project "{project_name}".

Requirements:
{requirements}

Generate valid JSON with proper structure, comments (if supported), and appropriate defaults.
Include all necessary sections for the configuration type.
"""

    def _get_requirements_prompt(self) -> str:
        """Get prompt template for requirements.txt generation."""
        return """
Generate a requirements.txt file for Python project "{project_name}".

Project type: {project_type}
Features: {features}
Skills: {skills}

Include:
- Core dependencies with version constraints
- Development dependencies
- Optional dependency groups
- Platform-specific dependencies if needed
- Clear comments and organization

Make it comprehensive but not overly restrictive.
"""

    def _get_test_code_prompt(self) -> str:
        """Get prompt template for test code generation."""
        return """
Generate Python test code for testing {component_name} in project "{project_name}".

Use pytest framework and include:
- Test class structure
- Setup and teardown methods
- Comprehensive test cases
- Mocking where appropriate
- Error case testing
- Assertion messages

Generate well-organized, maintainable test code.
"""

    def generate_file_content(
        self,
        file_type: str,
        context: Dict[str, Any],
        max_tokens: int = 4000,
        temperature: float = 0.7
    ) -> str:
        """Generate content for a specific file type.

        Args:
            file_type: Type of file to generate.
            context: Context variables for prompt template.
            max_tokens: Maximum tokens to generate.
            temperature: Temperature for generation.

        Returns:
            Generated file content.

        Raises:
            ValueError: If file_type is not supported.
            ClaudeGenerationError: If generation fails.
        """
        if file_type not in self.prompt_templates:
            raise ValueError(f"Unsupported file type: {file_type}")

        prompt_template = self.prompt_templates[file_type]
        prompt = prompt_template.format(**context)

        try:
            return self.sdk_client.generate_with_retry(
                prompt, max_tokens=max_tokens, temperature=temperature
            )
        except ClaudeGenerationError as e:
            raise ClaudeGenerationError(f"Failed to generate {file_type}: {e}")

    def generate_claude_directory(
        self,
        spec: ClaudeDirectorySpec,
        max_tokens_per_file: int = 4000,
        temperature: float = 0.7
    ) -> ClaudeDirectoryResult:
        """Generate complete Claude directory structure.

        Args:
            spec: Specification for directory generation.
            max_tokens_per_file: Max tokens for each file generation.
            temperature: Temperature for generation.

        Returns:
            Generation result with all files and directories.
        """
        # TODO: Implement comprehensive directory generation
        # This will use the template system combined with Claude generation

        result = ClaudeDirectoryResult(
            success=True,
            application_name=spec.application_name,
            output_dir=spec.output_dir,
            generated_files=[],
            generated_dirs=[],
            skills_included=[],
            warnings=[],
            errors=[],
            generation_time_seconds=0.0,
            total_files_generated=0,
            total_directories_created=0,
            total_bytes_written=0
        )

        # Placeholder implementation
        result.warnings.append("Intelligent generation not fully implemented yet")

        return result


def create_local_claude_client() -> ClaudeSDKClient:
    """Create a client configured for local Claude instance."""
    config = ClaudeAPIConfig(
        api_key=None,  # Use local instance
        base_url="http://localhost:8000",  # Default local Claude port
        local_mode=True
    )
    return ClaudeSDKClient(config)


def create_cloud_claude_client(api_key: str) -> ClaudeSDKClient:
    """Create a client configured for cloud Claude API."""
    config = ClaudeAPIConfig(
        api_key=api_key,
        base_url="https://api.anthropic.com",
        local_mode=False
    )
    return ClaudeSDKClient(config)


def test_claude_connection(api_key: Optional[str] = None) -> bool:
    """Test connection to Claude API.

    Args:
        api_key: API key for cloud testing. If None, tests local connection.

    Returns:
        True if connection successful, False otherwise.
    """
    try:
        if api_key:
            client = create_cloud_claude_client(api_key)
        else:
            client = create_local_claude_client()

        return client.validate_api_connection()
    except ClaudeGenerationError:
        return False