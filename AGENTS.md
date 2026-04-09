# AGENTS.md

## Meta-Agent Factory - Agent Development Guide

This document provides agent-specific guidance for working with the Meta-Agent Factory project.

**New Feature**: Auto-commit hook enabled! Changes will be automatically committed and pushed after each task.
**Enhanced**: Now with better commit messages showing what files were changed!
**Test**: Verifying enhanced commit message functionality!

### Quick Start Commands

**Agent Generation Workflow:**
```bash
# Generate agent from business requirements
claude "Create factory decision reporting agent using templates in docs/"

# Validate generated architecture  
claude "Review multi-agent team structure and security compliance"

# Execute comprehensive testing
claude "Run full test suite and generate validation report"
```

**Quality Assurance:**
```bash
# Security audit
claude "Execute security hooks and report vulnerabilities"

# Business compliance check
claude "Validate content against company standards template"

# Performance testing
claude "Run load tests and optimize resource usage"
```

**Deployment:**
```bash
# Create distribution package
claude "Generate complete deployment bundle with installation guide"

# CI/CD integration
claude "Setup GitHub Actions workflow for automated testing"
```

### Project Structure

- `.claude/settings.json`: Global configuration and hook definitions
- `.claude/skills/`: Task-specific instructions and helper scripts
- `.claude/hooks/`: Automation scripts for testing and security
- `CLAUDE.md`: Project encyclopedia and behavior guidelines
- `docs/`: Architecture decisions and business specifications
- `src/`: Business logic implementation source code

### Key Patterns

- **MAS-Zero Framework**: Decomposition → Instantiation → Evaluation
- **Semi-formal Reasoning**: Explicit preconditions, call tracing, verification
- **Multi-Agent Teams**: Specialized roles with coordinated workflows
- **Hook-based Automation**: SessionStart, PreToolUse, PostToolUse, Stop

### Testing Guidelines

- Always run unit tests after code generation
- Execute integration tests before final deployment
- Validate security and compliance requirements
- Test across different model configurations (Haiku/Sonnet/Opus)

### Security Protocols

- Fine-grained tool permission whitelisting
- Command validation through PreToolUse hooks
- Sandboxed execution environments
- Human confirmation for high-risk operations

### Support Resources

- Refer to CLAUDE.md for comprehensive framework guidance
- Check docs/ for architecture decisions and business specifications
- Use .claude/skills/ for task-specific instructions
- Consult hook scripts in .claude/hooks/ for automation patterns