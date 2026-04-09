# Meta-Agent Factory Workflow

## Process Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                        Meta-Agent Factory Workflow                    │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌───────────────┐    ┌───────────────┐    ┌─────────────────────┐  │
│  │   User Input   │    │ Requirement   │    │  Template & Skill   │  │
│  │  Acquisition   │───▶│  Analysis &   │───▶│   Selection &       │  │
│  │               │    │  Validation    │    │   Configuration     │  │
│  └───────────────┘    └───────────────┘    └─────────────────────┘  │
│         │                    │                         │             │
│         │                    │                         │             │
│         ▼                    ▼                         ▼             │
│  ┌───────────────┐    ┌───────────────┐    ┌─────────────────────┐  │
│  │  Interactive  │    │  YAML Config  │    │   Skill Repository  │  │
│  │    Prompt      │    │   Parsing     │    │     Access          │  │
│  │               │    │               │    │                     │  │
│  └───────────────┘    └───────────────┘    └─────────────────────┘  │
│                                                                     │
│         └───────────────────┬───────────────────┘                   │
│                             │                                       │
│                             ▼                                       │
│                  ┌─────────────────────┐                           │
│                  │  Claude SDK         │                           │
│                  │  Integration        │                           │
│                  │                     │                           │
│                  └─────────────────────┘                           │
│                             │                                       │
│                             ▼                                       │
│                  ┌─────────────────────┐                           │
│                  │  Intelligent        │                           │
│                  │  Generation         │                           │
│                  │  Engine            │                           │
│                  └─────────────────────┘                           │
│                             │                                       │
│                             ▼                                       │
│                  ┌─────────────────────┐                           │
│                  │  Directory & File  │                           │
│                  │  Generation        │                           │
│                  └─────────────────────┘                           │
│                             │                                       │
│                             ▼                                       │
│                  ┌─────────────────────┐                           │
│                  │  Validation &       │                           │
│                  │  Quality Check     │                           │
│                  └─────────────────────┘                           │
│                             │                                       │
│                             ▼                                       │
│                  ┌─────────────────────┐                           │
│                  │  Final Output      │                           │
│                  │  Delivery          │                           │
│                  └─────────────────────┘                           │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘

## Detailed Step-by-Step Process

### 1. User Input Acquisition
- **CLI Arguments**: Direct command-line parameter passing
- **Config Files**: YAML configuration files with detailed specifications
- **Interactive Mode**: Step-by-step guided configuration

### 2. Requirement Analysis & Validation
- **Schema Validation**: Ensure input conforms to expected formats
- **Dependency Checking**: Verify that requested features are compatible
- **Skill Availability**: Check if requested skills exist in repository

### 3. Template & Skill Selection
- **Template Matching**: Select appropriate template based on requirements
- **Skill Inclusion**: Identify which standard skills to include
- **Custom Skill Handling**: Process user-provided custom skills

### 4. Claude SDK Integration
- **Session Management**: Establish and maintain Claude session
- **Context Setup**: Provide proper context for intelligent generation
- **Error Handling**: Handle Claude API errors gracefully

### 5. Intelligent Generation Engine
- **Code Generation**: Use Claude to generate high-quality code
- **Documentation Creation**: Generate comprehensive documentation
- **Configuration Setup**: Create appropriate configuration files

### 6. Directory & File Generation
- **Structure Creation**: Build complete directory tree
- **File Writing**: Generate all necessary files with proper content
- **Permission Setup**: Set appropriate file permissions

### 7. Validation & Quality Check
- **Syntax Validation**: Check generated code for syntax errors
- **Dependency Validation**: Ensure all dependencies are properly specified
- **Integration Testing**: Run basic smoke tests

### 8. Final Output Delivery
- **Package Creation**: Create ready-to-use project package
- **Documentation**: Provide usage instructions and examples
- **Cleanup**: Remove any temporary files

## Input Specification Format

### YAML Configuration Example
```yaml
project:
  name: "my-awesome-agent"
  description: "A smart agent for data analysis"
  template_type: "agent_factory"
  output_dir: "./generated_projects"

skills:
  standard:
    - "data-analysis"
    - "chart-visualization"
    - "code-documentation"
  custom:
    - name: "my-custom-skill"
      path: "./custom_skills/my_skill"

features:
  - "web-api"
  - "database-integration"
  - "authentication"

claude_config:
  model: "claude-3-opus-20240229"
  temperature: 0.7
  max_tokens: 4000
```

### CLI Command Examples
```bash
# Basic generation
maf generate --name my-agent --template agent_factory

# With specific skills
maf generate --name data-agent --skills data-analysis chart-visualization

# Using config file
maf generate --config agent_config.yaml

# Interactive mode
maf generate --interactive
```

## Error Handling & Recovery

- **Input Validation Errors**: Provide clear error messages and suggestions
- **Claude API Errors**: Retry logic and fallback mechanisms
- **File System Errors**: Graceful handling of permission issues
- **Skill Dependency Errors**: Automatic dependency resolution

## Performance Considerations

- **Caching**: Cache template parsing and skill metadata
- **Parallel Processing**: Generate multiple files in parallel when possible
- **Memory Management**: Efficient handling of large file generation
- **Progress Reporting**: Real-time progress updates for long operations