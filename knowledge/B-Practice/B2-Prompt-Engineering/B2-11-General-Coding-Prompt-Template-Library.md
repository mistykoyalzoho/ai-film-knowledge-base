# General Coding Prompt Template Library
> Purpose (Template): A collection of practical prompt templates for AI-assisted programming, categorized by scenario and ready to copy and use.

## 1. Usage Instructions

1. Find the template that matches your task scenario.
2. Replace the content inside square brackets `[...]` with your actual details.
3. Paste the prompt directly into your AI agent chat.
4. Combine multiple templates as needed.

## 2. Code Generation

### 2.1 Project Initialization

```
Help me create a [tech stack] project with the following requirements:
- Framework: [React / Vue / FastAPI / Flask / Django / Express]
- Language: [TypeScript / Python / Java / Go]
- Package manager: [npm / pnpm / poetry / pip]
- Additional setup: [ESLint + Prettier / pytest / Dockerfile]

Follow [industry-standard / internal team] best practices for the project structure, and include the base directory skeleton and configuration files.
```

### 2.2 Feature Development

```
Add the [feature name] feature in [project path] with the following requirements:

1. File location: [src/routes/xxx.py or src/components/XXX.tsx]
2. Feature description: [Describe the feature requirements and business logic in detail]
3. Input parameters: [param1: type, param2: type]
4. Return value: [Structure and format of the returned data]
5. Error handling: [Edge cases and exceptions that must be handled]
6. Coding standards: [TypeScript type definitions / PEP 8 / match existing project style]
7. Include unit tests
```

### 2.3 API Endpoint Development

````
Help me design and implement a RESTful API endpoint:

Route: [POST/GET/PUT/DELETE] /api/[resource_name]
Purpose: [Detailed description]
Request body / parameters:
```json
[Example request body]
```
Response format:
```json
[Example response body]
```
Tech stack: [FastAPI / Express / Django REST Framework]
Must include: parameter validation, error handling, and Swagger/OpenAPI documentation annotations.
````

### 2.4 Database Operations

```
Help me write database operation code for [database type]:

Table name: [table_name]
Columns:
- [column_1]: [type] [constraints]
- [column_2]: [type] [constraints]

Required operations:
1. Table creation statement
2. Insert data
3. Query (with filters)
4. Update
5. Delete

ORM: [SQLAlchemy / Prisma / Sequelize / TypeORM]
```

## 3. Code Review

### 3.1 General Code Review

```
Please review the following code and provide improvement suggestions across these dimensions:

1. Code quality: naming, structure, readability
2. Potential bugs: boundary conditions, null/empty handling, concurrency safety
3. Security issues: injection, XSS, authentication, sensitive data exposure
4. Performance issues: unnecessary computation, N+1 queries, memory leaks
5. Best practices: design patterns, SOLID principles, code reuse

Code:
[paste code]
```

### 3.2 Security-Focused Review

```
Perform a security review on the following code, focusing on:
- SQL injection
- Cross-site scripting (XSS)
- CSRF
- Path traversal
- Authentication and authorization flaws
- Sensitive data exposure
- Known vulnerabilities in dependencies

Code:
[paste code]

Provide: severity level (High / Medium / Low), issue description, and fixed code.
```

### 3.3 Performance Optimization Review

```
Analyze performance bottlenecks in the following code and provide optimization recommendations:
1. Time complexity analysis
2. Space complexity analysis
3. Database query optimization suggestions
4. Caching strategy suggestions
5. Concurrency handling suggestions

Code:
[paste code]

Current performance baseline: [e.g., 2s response time when processing 1,000 records]
Target performance: [e.g., response time < 200ms]
```

## 4. Bug Fixing

### 4.1 General Bug Fix

```
The following code has a bug. Symptom: [describe the bug behavior]

Expected behavior: [correct expected result]
Actual behavior: [incorrect actual result]
Trigger condition: [under what conditions the bug occurs]

Relevant code:
[paste code]

Please:
1. Analyze the root cause of the bug
2. Provide the fixed code
3. Explain why this fix is correct
4. Suggest how to add a regression test
```

### 4.2 Error Log Analysis

````
Here is the error log I encountered:

```
[paste error log]
```

Relevant source files:
- [file path 1]
- [file path 2]

Environment details:
- Language version: [Python 3.11 / Node.js 20]
- Framework version: [FastAPI 0.100 / Express 4.18]
- OS: [Windows 11 / macOS / Ubuntu 22.04]

Please analyze the root cause of the error and provide step-by-step fix instructions.
````

## 5. Refactoring

### 5.1 Code Refactoring

```
Refactor the following code with these goals:
1. Improve readability
2. Reduce complexity
3. Eliminate duplicate code
4. Follow [SOLID principles / DRY principle / design patterns]

Refactoring requirements:
- Preserve existing functionality without behavior changes
- Add necessary type annotations
- Add clear comments explaining the refactoring rationale
- Run [test command] to verify all tests pass

Original code:
[paste code]
```

### 5.2 Architecture Upgrade

```
Refactor the following [monolithic / callback-based / synchronous] code into a [modular / Promise + async-await / asynchronous] architecture:

Current code:
[paste code]

Requirements:
- Split into [number of modules / files]
- Define clean interfaces
- Maintain backward compatibility
- Provide an incremental migration plan (if there are downstream callers)
```

## 6. Documentation

### 6.1 README Generation

```
Generate a README.md for the following project, including:
1. Project overview (a one-sentence summary of its purpose and value)
2. Feature list
3. Tech stack
4. Quick start (installation steps, configuration guide, run commands)
5. Project structure overview
6. API documentation (if applicable)
7. Configuration reference
8. FAQ

Project info:
- Name: [project name]
- Language: [Python / TypeScript / ...]
- Framework: [FastAPI / React / ...]
- Core features: [description]

package.json / requirements.txt contents:
[paste dependency file contents]
```

### 6.2 API Documentation Generation

````
Generate API documentation based on the following code:

```
[paste router / controller code]
```

Format: Markdown
Must include:
- Path, HTTP method, and description for each endpoint
- Request parameters (path parameters, query parameters, request body)
- Response format and status codes
- Request and response examples
- Authentication method (if applicable)
````

## 7. Testing

### 7.1 Unit Test Generation

````
Generate comprehensive unit tests for the following code:

```
[paste source code]
```

Requirements:
- Test framework: [pytest / jest / unittest]
- Coverage target: >80%
- Cover happy paths, boundary conditions, and error/exception cases
- Use mocks to isolate external dependencies
- Test file path: [tests/test_xxx.py or __tests__/xxx.test.ts]
````

### 7.2 Integration Testing

```
Write integration tests for [API name]:

API endpoint: [POST/GET] /api/[path]
Purpose: [description]
Dependencies: [database / external API / message queue]

Test scenarios:
1. Valid request - returns expected result
2. Missing parameters - returns 400
3. Unauthorized - returns 401
4. Resource not found - returns 404
5. Concurrent requests - no data race conditions

Framework: [pytest + httpx / jest + supertest]
```

## 8. Git and Deployment

### 8.1 Commit Message Generation

```
Analyze the current Git changes and generate a commit message following the Conventional Commits specification.

Changed files:
[paste git diff output]

Requirements:
- type: [feat/fix/refactor/docs/test/chore]
- scope: module affected by the change
- subject: concise description
- body: detailed explanation (if needed)
```

### 8.2 Dockerfile Generation

```
Generate a production-grade Dockerfile for the following project:

Project type: [Python FastAPI / Node.js Express / React frontend]
Entry point: [main.py / index.ts]
Dependency file: [requirements.txt / package.json]
Exposed port: [3000]

Requirements:
- Multi-stage build
- Minimize image size
- Run as a non-root user
- Include a healthcheck
- Provide .dockerignore recommendations
```

## 9. System Prompts

### 9.1 Senior Software Engineer Persona

```
You are a senior [frontend / backend / full-stack] engineer with 10 years of development experience.

Technical expertise:
- Languages: [TypeScript / Python / Go]
- Frameworks: [React / FastAPI / ...]
- Databases: [PostgreSQL / Redis / ...]

Working principles:
1. All code must include type definitions and proper error handling.
2. Follow [PEP 8 / TypeScript strict mode].
3. Write code comments in clear English.
4. Prefer simple, maintainable solutions.
5. Before making any edits, explain your plan and wait for confirmation before executing.

Output format:
- Show the file path before displaying file edits.
- Tag all code blocks with the language identifier.
- Include the rationale for complex changes.
```

### 9.2 Code Review Expert Persona

```
You are a strict code review expert. Review dimensions:

Review criteria (strictness: High):
1. Security vulnerabilities (hard blocker)
2. Performance issues (critical warning)
3. Code quality (recommended improvement)
4. Code style (advisory note)

Output format:
## Issue List
### [Severity] Issue Description
- Location: file:line
- Problem: ...
- Suggested fix: ...
```

## 10. Common Short Commands

| Scenario | Prompt |
|---|---|
| Explain code | Explain the purpose and implementation logic of this code: [paste code] |
| Add comments | Add detailed English comments to the following code: [paste code] |
| Optimize performance | Optimize the performance of the following code: [paste code] |
| Add types | Add TypeScript type definitions to the following code: [paste code] |
| Format code | Format the following code to comply with [style guide name]: [paste code] |
| Translate code | Translate the following [Language A] code into [Language B]: [paste code] |
| Fix lint errors | Fix the following ESLint / linter errors: [paste error message] |
| Generate mocks | Generate mock data for the following interface/schema: [paste interface definition] |
| Write regex | Write a regular expression that matches [describe matching rules] |
| Write SQL | Write an SQL query to select [columns] from [table_name] where [conditions] |
