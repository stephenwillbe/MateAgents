# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **Meta-Agent Factory** - an automated system for generating and distributing Agent applications using Claude Code as the core framework. The system transforms business requirements into production-ready Agent applications with complete documentation, testing, and deployment packages.

## Core Framework Architecture

### Claude Code Tool System
This project leverages Claude Code's 40+ atomic capabilities organized into:

- **File Operations**: `FileEditTool`, `FileReadTool`, `NotebookEditTool` - precise code block replacement
- **Environment Perception**: `BashTool`, `GlobTool`, `GrepTool` - stateful Bash sessions and code search
- **External Connections**: `WebSearchTool`, `WebFetchTool`, `MCPTool` - dynamic documentation and external app integration
- **Agent Coordination**: `AgentTool`, `SendMessageTool`, `TeamCreateTool` - multi-agent lifecycle management
- **Interaction & Feedback**: `AskUserQuestion`, `ComputerUse` - human-in-the-loop and GUI automation

### Memory Management System
- **Static Memory (CLAUDE.md)**: Project charter defining tech stack, naming conventions, architecture decisions
- **Dynamic Memory (MEMORY.md)**: Cross-session persistent memory for build issues and API changes
- **Context Compression (/compact)**: Automatic conversation summarization to preserve decision chains

### Hook System for Deterministic Automation
- **SessionStart**: Git status sync, environment variable injection
- **PreToolUse**: Static security auditing, dangerous command interception
- **PostToolUse**: Automatic code formatting (Prettier/Black), unit test validation
- **Stop**: Quality gate enforcement, integration test requirement

## Development Workflows

### Agent Generation Process (MAS-Zero Framework)
1. **Decomposition**: Analyze requirements, identify sub-agent roles
2. **Instantiation**: Generate role-specific code with appropriate tool permissions
3. **Evaluation & Feedback**: Simulate execution, assess completeness, iterate improvements

### Model Selection Strategy
- **Exploration (Haiku)**: Directory scanning, tech stack identification
- **Core Logic (Sonnet)**: SDK code generation, complex business functions
- **Architecture Review (Opus)**: Multi-agent team design, security vulnerability detection
- **Production (Opus)**: Complex refactoring, autonomous debugging

### Semi-formal Reasoning Pattern
Always structure code generation with:
1. Explicit preconditions and assumptions
2. Function call path tracing
3. Verification conclusions in code comments

## Project Structure Standards

### Claude Agent Workspace Model
```
.claude/
  settings.json    # Global configuration and hook definitions
  skills/          # Task-specific instructions and helper scripts
  hooks/           # Automation testing, formatting, security guards
CLAUDE.md          # High-level project encyclopedia and agent behavior guide
AGENTS.md          # Agent-specific README with key commands and test paths
docs/              # Architecture Decision Records (ADR) and business specifications
src/               # Business logic implementation source code
```

## Multi-Agent Team Coordination

### Role Definitions
- **Agent Development Engineer**: Technical implementation, tool configuration, project assembly
- **Business Content Engineer**: Domain expertise, content generation (Excel, PDF, HTML, Markdown)
- **Quality Assurance Inspector**: Compliance checking, version comparison, optimization suggestions

### Team Coordination Patterns
- **Sequential Flow**: Linear workflow with step dependency
- **Operator Pattern**: Master agent delegates to specialized sub-agents
- **Split-and-Merge**: Parallel independent tasks with result merging
- **Headless Mode**: Fully automated execution for scheduled tasks

## Quality Assurance & Security

### Safety Protocols
- **Permission Restrictions**: Fine-grained tool access whitelisting
- **Sandboxing**: Default directory and command restrictions
- **Hook-based Protection**: Pre-execution command validation
- **Human-in-the-Loop**: High-risk task confirmation requirements

### Validation Procedures
- Automated unit test generation and execution
- Integration test enforcement through Stop hooks
- Compliance checking against business standards
- Security vulnerability scanning

## Deployment & Distribution

### Packaging Formats
- **GitHub Template Repository**: Forkable starting point
- **npm Plugin Package**: Installable via `claude plugin install`
- **Local Skills Library**: Immediate availability in `~/.claude/skills/`

### CI/CD Integration
- Automatic GitHub Actions/GitLab CI configuration generation
- PR-triggered automated code review and testing
- Production deployment automation

## Common Development Commands

### Agent Generation Workflow
```bash
# Analyze business requirements and generate agent blueprint
claude "Generate agent for factory decision reporting using provided business templates"

# Review and validate generated architecture
claude "Review multi-agent team structure for security compliance"

# Execute comprehensive testing
claude "Run full test suite and generate validation report"
```

### Quality Assurance
```bash
# Run automated security checks
claude "Execute security audit hook and report vulnerabilities"

# Validate business compliance
claude "Check generated content against company standards template"

# Performance testing
claude "Run load testing and optimize resource usage"
```

### Deployment Procedures
```bash
# Package for distribution
claude "Generate complete deployment package with installation guide"

# Integrate with CI/CD
claude "Create GitHub Actions workflow for automated testing"

# Update documentation
claude "Regenerate AGENTS.md with latest command references"
```

## Best Practices

- Always use semi-formal reasoning with explicit preconditions and verification
- Implement comprehensive hook-based automation for quality assurance
- Follow Claude Agent Workspace Model directory structure standards
- Utilize appropriate model selection based on task complexity
- Maintain strict security protocols through permission restrictions and sandboxing
- Generate complete documentation including AGENTS.md for future maintenance

## References

- Claude Code Official Documentation
- Claude Agent SDK Integration Templates
- MAS-Zero Framework for Agent Design
- Semi-formal Reasoning Patterns for Code Generation
- Enterprise Security and Compliance Standards