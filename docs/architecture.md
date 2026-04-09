# Meta-Agent Factory Architecture

## System Overview

This is a Python-based system that generates complete Claude engineering directory structures based on user requirements, using Claude SDK for intelligent generation.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    Meta-Agent Factory                       │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────────┐  │
│  │   Input     │    │  Template   │    │  Claude SDK     │  │
│  │ Processing  │────│  Management │────│  Integration    │  │
│  │             │    │             │    │                 │  │
│  └─────────────┘    └─────────────┘    └─────────────────┘  │
│         │                          │              │         │
│         ▼                          ▼              ▼         │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────────┐  │
│  │  Skill      │    │  Directory  │    │  Output         │  │
│  │  Selection  │────│  Generator  │────│  Validation     │  │
│  │             │    │             │    │                 │  │
│  └─────────────┘    └─────────────┘    └─────────────────┘  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
                               │
                               ▼
                     ┌───────────────────┐
                     │ Generated Claude  │
                     │ Project Directory  │
                     └───────────────────┘
```

## Component Details

### 1. Input Processing
- **User Requirements**: CLI arguments, YAML config files, interactive prompts
- **Validation**: Schema validation using Pydantic models
- **Normalization**: Standardize input formats for processing

### 2. Template Management
- **Template Types**: Basic Claude, Custom Skills, Agent Factory, Full Stack
- **Template Storage**: Jinja2 templates stored in `src/templates/`
- **Template Selection**: Dynamic selection based on user requirements

### 3. Claude SDK Integration
- **Local Claude Access**: Use Claude SDK to call local Claude instance
- **Intelligent Generation**: Leverage Claude's code generation capabilities
- **Context Management**: Maintain session context for coherent generation

### 4. Skill Selection
- **Standard Skills**: Pre-built skills from `src/public/skills/`
- **Custom Skills**: User-provided skills with custom paths
- **Skill Validation**: Ensure skill compatibility and dependencies

### 5. Directory Generator
- **Structure Creation**: Generate complete Claude project structure
- **File Generation**: Create all necessary files (CLAUDE.md, AGENTS.md, skills, etc.)
- **Configuration Setup**: Set up proper configuration files

### 6. Output Validation
- **Syntax Checking**: Validate generated code and configurations
- **Dependency Validation**: Ensure all dependencies are properly specified
- **Integration Testing**: Basic smoke tests for generated projects

## Data Flow

```
User Input → Requirement Analysis → Template Selection → Skill Mapping
     │                                         │              │
     │                                         │              │
     ▼                                         ▼              ▼
Claude SDK → Intelligent Generation → Directory Creation → Validation
     │                                         │              │
     │                                         │              │
     └────────────────────────────────────────┴──────────────┘
                               │
                               ▼
                     Final Project Delivery
```

## File Structure to Generate

Each generated Claude project will include:

```
project_name/
├── .claude/
│   ├── settings.json
│   ├── skills/
│   └── hooks/
├── CLAUDE.md
├── AGENTS.md
├── docs/
│   └── architecture.md
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── requirements.txt
└── README.md
```

## Technology Stack

- **Python 3.12**: Core implementation language
- **Claude SDK**: For intelligent code generation
- **Jinja2**: Template engine for file generation
- **Pydantic**: Data validation and serialization
- **Click**: Command-line interface
- **PyYAML**: Configuration file parsing