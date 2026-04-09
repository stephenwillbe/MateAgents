# Meta-Agent Factory Sequence Diagram

```
sequenceDiagram
    participant User
    participant CLI
    participant InputProcessor
    participant TemplateManager
    participant SkillSelector
    participant ClaudeSDK
    DirectoryGenerator->>+OutputValidator: validate output
    OutputValidator-->>-DirectoryGenerator: validation results
    DirectoryGenerator->>+User: deliver final project

    User->>+CLI: maf generate --config project.yaml
    CLI->>+InputProcessor: parse and validate config
    InputProcessor-->>-CLI: validated requirements
    
    CLI->>+TemplateManager: select appropriate template
    TemplateManager-->>-CLI: selected template
    
    CLI->>+SkillSelector: identify required skills
    SkillSelector->>+SkillRepository: get skill metadata
    SkillRepository-->>-SkillSelector: skill information
    SkillSelector-->>-CLI: skill selection results
    
    CLI->>+ClaudeSDK: initialize session
    ClaudeSDK-->>-CLI: session ready
    
    loop For each file to generate
        CLI->>+ClaudeSDK: generate file content
        ClaudeSDK->>+ClaudeAI: send generation prompt
        ClaudeAI-->>-ClaudeSDK: generated content
        ClaudeSDK-->>-CLI: formatted file content
    end
    
    CLI->>+DirectoryGenerator: create project structure
    DirectoryGenerator->>+FileSystem: create directories
    FileSystem-->>-DirectoryGenerator: directories created
    
    loop For each file
        DirectoryGenerator->>+FileSystem: write file content
        FileSystem-->>-DirectoryGenerator: file written
    end
    
    DirectoryGenerator->>+OutputValidator: validate output
    OutputValidator-->>-DirectoryGenerator: validation results
    DirectoryGenerator->>+User: deliver final project
```

## Component Interactions Explained

### 1. User to CLI Interaction
- User invokes the CLI with a configuration file
- CLI parses command line arguments and options
- Configuration file is loaded and processed

### 2. Input Processing Phase
- InputProcessor validates the configuration schema
- Requirements are analyzed and normalized
- Any input errors are reported back to user

### 3. Template Selection
- TemplateManager selects appropriate template based on requirements
- Template configuration is loaded and prepared
- Template variables are resolved

### 4. Skill Management
- SkillSelector identifies required standard skills
- SkillRepository provides metadata about available skills
- Custom skills are validated and integrated
- Dependency conflicts are resolved

### 5. Claude SDK Integration
- ClaudeSDK establishes a session with the local Claude instance
- Authentication and configuration are handled
- Session context is maintained for coherent generation

### 6. Intelligent Generation Loop
- For each file in the template, a generation request is made
- ClaudeSDK sends carefully crafted prompts to Claude AI
- Generated content is received and formatted
- File-specific processing is applied

### 7. Directory Generation
- DirectoryGenerator creates the complete project structure
- FileSystem operations create all necessary directories
- Each file is written with proper content and permissions

### 8. Validation & Delivery
- OutputValidator checks the generated project for quality
- Syntax validation, dependency checking, and integration tests
- Final project is delivered to the user with comprehensive documentation

## Message Flow Details

### Claude Generation Prompts
Each file generation uses a specific prompt template:

```python
# Example prompt for CLAUDE.md
generate_claude_md_prompt = """
Generate a comprehensive CLAUDE.md file for a {project_type} project.
The project is named "{project_name}" and has this description: {project_description}

Include these sections:
- Project Overview
- Core Framework Architecture  
- Development Workflows
- Quality Assurance & Security
- Deployment & Distribution
- Common Development Commands
- Best Practices

Make it professional and comprehensive, following standard Claude documentation patterns.
"""

# Example prompt for skill files
generate_skill_prompt = """
Generate a Claude skill file for {skill_name} functionality.
The skill should:
- {skill_requirements}
- Use appropriate tool permissions
- Include proper documentation
- Follow Claude skill format standards
"""
```

### Error Handling Flow
```
sequenceDiagram
    participant CLI
    participant InputProcessor
    participant ErrorHandler
    participant User
    
    CLI->>+InputProcessor: process input
    InputProcessor->>+ErrorHandler: validate input
    alt Validation Error
        ErrorHandler-->>-InputProcessor: validation error
        InputProcessor-->>-CLI: error details
        CLI->>+User: show error message
    else
        InputProcessor-->>-CLI: valid input
    end
```

### Retry Mechanism for Claude API
```
sequenceDiagram
    participant Generator
    participant ClaudeSDK
    participant ClaudeAI
    participant RetryManager
    
    Generator->>+ClaudeSDK: generate content
    ClaudeSDK->>+ClaudeAI: send request
    alt API Error
        ClaudeAI-->>-ClaudeSDK: error response
        ClaudeSDK->>+RetryManager: handle error
        RetryManager->>RetryManager: wait and retry
        RetryManager-->>-ClaudeSDK: retry instruction
        ClaudeSDK->>+ClaudeAI: retry request
    else Success
        ClaudeAI-->>-ClaudeSDK: successful response
    end
    ClaudeSDK-->>-Generator: final result
```

## Performance Optimization Points

1. **Batch Processing**: Group similar file generations to reduce API calls
2. **Template Caching**: Cache parsed templates to avoid repeated parsing
3. **Skill Metadata Caching**: Cache skill information to avoid repeated filesystem access
4. **Parallel Generation**: Generate independent files in parallel when possible
5. **Connection Pooling**: Reuse Claude SDK connections for multiple requests

## Security Considerations

1. **Input Sanitization**: Validate and sanitize all user input
2. **File Path Validation**: Prevent directory traversal attacks
3. **Skill Validation**: Validate custom skills before inclusion
4. **API Key Protection**: Secure handling of Claude API credentials
5. **Output Validation**: Validate generated code before execution