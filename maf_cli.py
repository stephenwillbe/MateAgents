#!/usr/bin/env python3
"""
Meta-Agent Factory CLI Interface

Command-line interface for generating agent applications from templates.
"""

import click
import json
import yaml
from pathlib import Path
from typing import Optional

from src.meta_agent_factory.core.generator import AgentGenerator
from src.meta_agent_factory.models import AgentSpecification, Requirement, AgentType


@click.group()
@click.version_option("0.1.0", "--version", "-v", message="%(prog)s v%(version)s")
def cli():
    """Meta-Agent Factory - Generate agent applications from templates."""
    pass


@cli.command()
@click.argument('spec_file', type=click.Path(exists=True))
@click.option('--output-dir', '-o', default='./output', help='Output directory')
def generate(spec_file: str, output_dir: str):
    """Generate an agent from specification file."""
    try:
        # Load specification
        with open(spec_file, 'r', encoding='utf-8') as f:
            if spec_file.endswith('.json'):
                spec_data = json.load(f)
            else:
                spec_data = yaml.safe_load(f)

        # Create specification object
        spec = AgentSpecification(**spec_data)

        # Generate agent
        generator = AgentGenerator()
        result = generator.generate_agent(spec)

        # Create output directory
        output_path = Path(output_dir) / spec.name.replace(' ', '_')
        output_path.mkdir(parents=True, exist_ok=True)

        # Save generated files
        if result.success:
            # Save source code
            source_file = output_path / f"{spec.name.replace(' ', '_')}_agent.py"
            with open(source_file, 'w', encoding='utf-8') as f:
                f.write(result.source_code)

            # Save documentation
            docs_file = output_path / "README.md"
            with open(docs_file, 'w', encoding='utf-8') as f:
                f.write(result.documentation)

            # Save requirements
            requirements_file = output_path / "requirements.txt"
            with open(requirements_file, 'w', encoding='utf-8') as f:
                f.write("\n".join(result.dependencies))

            click.echo(f"✅ Agent generated successfully!")
            click.echo(f"📁 Output directory: {output_path}")
            click.echo(f"📄 Source code: {source_file}")
            click.echo(f"📖 Documentation: {docs_file}")
            click.echo(f"📦 Dependencies: {requirements_file}")

        else:
            click.echo(f"❌ Generation failed!")
            for error in result.errors:
                click.echo(f"   Error: {error}")

    except Exception as e:
        click.echo(f"❌ Error: {str(e)}")


@cli.command()
def list_templates():
    """List available agent templates."""
    generator = AgentGenerator()
    templates = generator.template_loader.list_templates()

    click.echo("Available Templates:")
    for name, description in templates.items():
        click.echo(f"  • {name}: {description}")


@cli.command()
@click.argument('agent_type')
@click.option('--name', '-n', required=True, help='Agent name')
@click.option('--description', '-d', required=True, help='Agent description')
@click.option('--output', '-o', default='agent_spec.yaml', help='Output specification file')
def create_spec(agent_type: str, name: str, description: str, output: str):
    """Create a basic agent specification file."""
    try:
        # Validate agent type
        valid_types = [t.value for t in AgentType]
        if agent_type not in valid_types:
            click.echo(f"Invalid agent type. Choose from: {', '.join(valid_types)}")
            return

        # Create basic specification
        spec = {
            'agent_type': agent_type,
            'name': name,
            'description': description,
            'requirements': [
                {'name': 'core_functionality', 'description': 'Basic agent operations', 'priority': 1}
            ],
            'dependencies': [],
            'output_formats': ['json', 'txt']
        }

        # Save specification
        with open(output, 'w', encoding='utf-8') as f:
            yaml.dump(spec, f, default_flow_style=False, allow_unicode=True)

        click.echo(f"✅ Specification created: {output}")

    except Exception as e:
        click.echo(f"❌ Error: {str(e)}")


if __name__ == "__main__":
    cli()