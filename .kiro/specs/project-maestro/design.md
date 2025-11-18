# Project Maestro - Design Document

## Overview

Project Maestro is an AI orchestration system built on a simple, readable architecture that coordinates specialized agents to execute business goals. The design prioritizes clarity over complexity, using straightforward patterns that any developer can understand and maintain.

The system follows a hub-and-spoke model where Project Maestro acts as the central coordinator, and specialized agents handle domain-specific work. Communication flows through clear interfaces, and the entire execution process is transparent and traceable.

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Project Maestro                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Goal Parser  │→ │ Task Planner │→ │  Orchestrator│      │
│  └──────────────┘  └──────────────┘  └──────┬───────┘      │
│                                              │               │
└──────────────────────────────────────────────┼───────────────┘
                                               │
                    ┌──────────────────────────┼──────────────────────────┐
                    │                          │                          │
                    ▼                          ▼                          ▼
            ┌───────────────┐         ┌───────────────┐         ┌───────────────┐
            │  Sales Agent  │         │Marketing Agent│         │  Comms Agent  │
            │  (Salesforce) │         │   (HubSpot)   │         │    (Slack)    │
            └───────────────┘         └───────────────┘         └───────────────┘
                    │                          │                          │
                    ▼                          ▼                          ▼
            ┌───────────────┐         ┌───────────────┐         ┌───────────────┐
            │  Dev Agent    │         │  API Clients  │         │  API Clients  │
            │    (Jira)     │         │               │         │               │
            └───────────────┘         └───────────────┘         └───────────────┘
```

### Design Principles

1. **Simplicity First**: Each component has one clear responsibility
2. **Readable Code**: Prefer explicit over clever; verbose over terse
3. **Transparent Execution**: Every action is logged and traceable
4. **Fail Gracefully**: Errors are caught, logged, and reported clearly
5. **Easy to Test**: Components are isolated and mockable

## Components and Interfaces

### 1. Goal Parser

**Responsibility**: Convert natural language goals into structured data

```python
from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TimeRange(BaseModel):
    start: datetime
    end: datetime

class GoalEntities(BaseModel):
    time_range: Optional[TimeRange] = None
    target_audience: Optional[str] = None  # e.g., "hot leads", "active customers"
    actions: list[str] = []  # e.g., ["query", "email", "notify"]

class ParsedGoal(BaseModel):
    original_text: str
    intent: str  # e.g., "follow_up", "generate_report", "update_records"
    entities: GoalEntities
    confidence: float  # 0-1 score
    ambiguities: list[str] = []  # List of unclear parts needing clarification

class GoalParser:
    """Parse natural language goals using LangChain"""
    
    def parse(self, goal_text: str) -> ParsedGoal:
        # Use LangChain for NLP parsing with clear logic
        # Returns structured goal or lists ambiguities
        pass
```

### 2. Task Planner

**Responsibility**: Break goals into agent-specific tasks with dependencies

```python
from enum import Enum
from typing import Any, Literal

class AgentType(str, Enum):
    SALES = "sales"
    MARKETING = "marketing"
    COMMS = "comms"
    DEV = "dev"

class TaskStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"

class Task(BaseModel):
    id: str
    agent_type: AgentType
    action: str  # Clear verb: "query", "create", "send", "log"
    parameters: dict[str, Any]
    depends_on: list[str] = []  # Task IDs that must complete first
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[Any] = None
    error: Optional[str] = None

class ExecutionPlan(BaseModel):
    goal_id: str
    tasks: list[Task]
    created_at: datetime

class TaskPlanner:
    """Generate execution plans from parsed goals"""
    
    def create_plan(self, goal: ParsedGoal) -> ExecutionPlan:
        # Generate tasks based on goal intent
        # Assign to appropriate agents
        # Set up dependency chains
        pass
```

### 3. Orchestrator

**Responsibility**: Execute tasks in correct order, manage agent coordination

```python
import asyncio
from typing import Dict, Set

class ExecutionContext(BaseModel):
    plan_id: str
    completed_tasks: dict[str, Any] = {}  # task_id -> result
    running_tasks: set[str] = set()
    failed_tasks: dict[str, str] = {}  # task_id -> error

class Orchestrator:
    """Execute tasks in correct order with agent coordination"""
    
    async def execute(self, plan: ExecutionPlan) -> 'ExecutionReport':
        # 1. Initialize context
        # 2. Find tasks with no dependencies
        # 3. Execute ready tasks (concurrently when possible using asyncio)
        # 4. Update context as tasks complete
        # 5. Repeat until all tasks done or critical failure
        # 6. Generate report
        pass
    
    async def _execute_task(self, task: Task, context: ExecutionContext) -> Any:
        # Route to appropriate agent
        # Pass context data from dependencies
        # Handle errors gracefully
        pass
```

### 4. Agent Base Class

**Responsibility**: Provide common structure for all agents

```python
from abc import ABC, abstractmethod
import structlog

class Agent(ABC):
    """Base class for all specialized agents"""
    
    def __init__(self, config: 'AgentConfig'):
        self.config = config
        self.api_client = None
        self.logger = structlog.get_logger()
    
    @abstractmethod
    async def execute_task(self, task: Task, context: dict[str, Any]) -> Any:
        """Execute a task with given context"""
        pass
    
    async def call_api(self, endpoint: str, params: dict) -> Any:
        """Common API calling logic with error handling and retry"""
        # Retry logic with exponential backoff
        # Logging for all requests/responses
        pass
    
    def log_action(self, action: str, details: dict) -> None:
        """Consistent logging format across all agents"""
        self.logger.info(action, **details)
```

### 5. Specialized Agents

Each agent extends the base class and implements domain-specific logic:

```python
class SalesAgent(Agent):
    """Agent for Salesforce operations"""
    
    async def execute_task(self, task: Task, context: dict[str, Any]) -> Any:
        match task.action:
            case 'query_leads':
                return await self._query_leads(task.parameters)
            case 'update_opportunity':
                return await self._update_opportunity(task.parameters)
            case _:
                raise ValueError(f"Unknown action: {task.action}")
    
    async def _query_leads(self, params: dict) -> Any:
        # Build SOQL query
        # Call Salesforce API using simple-salesforce
        # Parse and return results
        pass

class MarketingAgent(Agent):
    """Agent for HubSpot marketing operations"""
    
    async def execute_task(self, task: Task, context: dict[str, Any]) -> Any:
        match task.action:
            case 'draft_email':
                return await self._draft_email(task.parameters, context)
            case 'create_campaign':
                return await self._create_campaign(task.parameters)
            case _:
                raise ValueError(f"Unknown action: {task.action}")
    
    async def _draft_email(self, params: dict, context: dict) -> Any:
        # Get recipient data from context (e.g., from Sales Agent)
        # Generate personalized content using LangChain
        # Create draft in HubSpot
        pass

class CommsAgent(Agent):
    """Agent for Slack communications"""
    
    async def execute_task(self, task: Task, context: dict[str, Any]) -> Any:
        match task.action:
            case 'send_notification':
                return await self._send_notification(task.parameters, context)
            case _:
                raise ValueError(f"Unknown action: {task.action}")
    
    async def _send_notification(self, params: dict, context: dict) -> Any:
        # Format message with context data
        # Resolve channel/user IDs
        # Send via Slack API
        pass

class DevAgent(Agent):
    """Agent for Jira development tracking"""
    
    async def execute_task(self, task: Task, context: dict[str, Any]) -> Any:
        match task.action:
            case 'log_improvement':
                return await self._log_improvement(task.parameters)
            case 'create_task':
                return await self._create_task(task.parameters)
            case _:
                raise ValueError(f"Unknown action: {task.action}")
    
    async def _log_improvement(self, params: dict) -> Any:
        # Create Jira issue
        # Set appropriate fields and labels
        pass
```

## Data Models

### Django Models (for persistence)

```python
from django.db import models
from django.contrib.postgres.fields import JSONField

class Goal(models.Model):
    """Store goal execution history"""
    goal_text = models.TextField()
    parsed_data = models.JSONField()
    status = models.CharField(max_length=20, choices=[
        ('parsing', 'Parsing'),
        ('planning', 'Planning'),
        ('executing', 'Executing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class ExecutionPlanModel(models.Model):
    """Store execution plans"""
    goal = models.ForeignKey(Goal, on_delete=models.CASCADE)
    plan_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

class TaskExecution(models.Model):
    """Store individual task execution results"""
    plan = models.ForeignKey(ExecutionPlanModel, on_delete=models.CASCADE)
    task_id = models.CharField(max_length=100)
    agent_type = models.CharField(max_length=50)
    action = models.CharField(max_length=100)
    status = models.CharField(max_length=20)
    result = models.JSONField(null=True, blank=True)
    error = models.TextField(null=True, blank=True)
    started_at = models.DateTimeField(null=True)
    completed_at = models.DateTimeField(null=True)

class AgentConfiguration(models.Model):
    """Store agent API configurations"""
    agent_type = models.CharField(max_length=50, unique=True)
    api_endpoint = models.URLField()
    credentials_encrypted = models.TextField()
    rate_limit_per_minute = models.IntegerField(default=60)
    rate_limit_per_hour = models.IntegerField(default=1000)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

### API Endpoints (Django REST Framework)

```python
# REST API endpoints
POST   /api/goals/                    # Submit a new goal
GET    /api/goals/{id}/               # Get goal status
GET    /api/goals/{id}/report/        # Get execution report
POST   /api/goals/{id}/approve/       # Approve execution plan
GET    /api/goals/{id}/progress/      # Get real-time progress

POST   /api/agents/config/            # Configure agent credentials
GET    /api/agents/config/{type}/     # Get agent configuration
POST   /api/agents/test/{type}/       # Test agent connection

# WebSocket for real-time updates (optional)
WS     /ws/goals/{id}/progress/       # Real-time progress updates
```

### Configuration

```python
class CredentialType(str, Enum):
    OAUTH = "oauth"
    API_KEY = "api_key"
    BASIC = "basic"

class Credentials(BaseModel):
    type: CredentialType
    value: str  # Encrypted

class RateLimits(BaseModel):
    requests_per_minute: int
    requests_per_hour: int

class AgentConfig(BaseModel):
    agent_type: str
    api_endpoint: str
    credentials: Credentials
    rate_limits: Optional[RateLimits] = None

class LoggingConfig(BaseModel):
    level: Literal['debug', 'info', 'warn', 'error']
    destination: str

class SystemConfig(BaseModel):
    agents: list[AgentConfig]
    logging: LoggingConfig
```

### Execution Report

```python
class ExecutionStatus(str, Enum):
    SUCCESS = "success"
    PARTIAL_SUCCESS = "partial_success"
    FAILED = "failed"

class TasksSummary(BaseModel):
    total: int
    completed: int
    failed: int

class AgentAction(BaseModel):
    agent: str
    action: str
    outcome: str
    data: Optional[Any] = None

class ExecutionError(BaseModel):
    task_id: str
    agent: str
    error: str
    timestamp: datetime

class Metrics(BaseModel):
    leads_contacted: int = 0
    emails_sent: int = 0
    notifications_sent: int = 0
    issues_created: int = 0

class ExecutionReport(BaseModel):
    goal_id: str
    original_goal: str
    start_time: datetime
    end_time: datetime
    status: ExecutionStatus
    tasks_summary: TasksSummary
    agent_actions: list[AgentAction]
    errors: list[ExecutionError]
    metrics: Metrics
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property Reflection

After reviewing all testable criteria, several properties can be consolidated:

- Properties 3.1-3.5 (Sales Agent operations) share common patterns with 4.1-4.5 (Marketing), 5.1-5.5 (Comms), and 6.1-6.5 (Dev) - these can be generalized into agent behavior properties
- Properties 8.1-8.4 (progress monitoring) are all about status updates and can be combined into a single comprehensive property
- Properties 9.1-9.4 (report generation) can be consolidated into one property about report completeness
- Properties 10.2-10.3 (credential security) can be combined into one security property

### Core Properties

**Property 1: Goal parsing completeness**
*For any* natural language goal string, the parser should return a ParsedGoal object with all required fields (originalText, intent, entities, confidence, ambiguities) populated.
**Validates: Requirements 1.1**

**Property 2: Ambiguity detection**
*For any* goal containing undefined terms or unclear references, the parser should flag them in the ambiguities array.
**Validates: Requirements 1.2**

**Property 3: Time period resolution**
*For any* goal containing relative time references (e.g., "last week", "this month"), the parser should resolve them to specific date ranges that are correct relative to the current date.
**Validates: Requirements 1.4**

**Property 4: Entity mapping consistency**
*For any* recognized business entity in a goal, the parser should map it to the same queryable criteria across all invocations.
**Validates: Requirements 1.5**

**Property 5: Plan completeness**
*For any* parsed goal, the generated execution plan should contain at least one task for each action implied by the goal's intent.
**Validates: Requirements 2.1**

**Property 6: Task assignment correctness**
*For any* task in an execution plan, the assigned agent type should match the domain of the task's action (sales tasks → SalesAgent, marketing tasks → MarketingAgent, etc.).
**Validates: Requirements 2.2**

**Property 7: Dependency ordering**
*For any* execution plan with task dependencies, no task should begin execution before all tasks in its dependsOn list have completed.
**Validates: Requirements 2.3, 7.1**

**Property 8: Agent task execution**
*For any* agent and any valid task for that agent's domain, the agent should either return a result or throw a clear error - never silently fail or hang.
**Validates: Requirements 3.1, 3.3, 4.1, 4.2, 5.1, 5.2, 6.1, 6.2**

**Property 9: Error propagation**
*For any* agent task that fails, the error should be captured and included in the execution context with the task ID and error message.
**Validates: Requirements 3.4, 6.5, 8.4**

**Property 10: API retry behavior**
*For any* agent encountering a retryable API error (rate limit, timeout), the agent should retry with exponential backoff before reporting failure.
**Validates: Requirements 4.5, 5.5**

**Property 11: Data flow between tasks**
*For any* task B that depends on task A, task B should receive task A's result in its execution context.
**Validates: Requirements 7.2**

**Property 12: Concurrent execution**
*For any* set of tasks with no dependencies between them, the orchestrator should start them concurrently rather than sequentially.
**Validates: Requirements 7.3**

**Property 13: Status tracking accuracy**
*For any* task in an execution plan, its status should accurately reflect its current state (pending → running → completed/failed) and never skip states or regress.
**Validates: Requirements 8.1, 8.2, 8.3**

**Property 14: Report completeness**
*For any* completed execution, the final report should include all tasks, their outcomes, any errors that occurred, and computed metrics.
**Validates: Requirements 9.1, 9.2, 9.3, 9.5**

**Property 15: Credential security**
*For any* stored API credential, it should be encrypted at rest and never appear in plaintext in logs or error messages.
**Validates: Requirements 10.2, 10.3**

**Property 16: Adaptive recovery**
*For any* failed non-critical task, the orchestrator should attempt to continue execution with remaining tasks rather than immediately aborting the entire plan.
**Validates: Requirements 11.1, 11.3**

## Error Handling

### Error Categories

1. **Parse Errors**: Goal cannot be understood
   - Response: Return ParsedGoal with high ambiguity list, ask for clarification

2. **Planning Errors**: Cannot create valid execution plan
   - Response: Explain what's missing or unclear, suggest alternatives

3. **Agent Errors**: Task execution fails
   - Response: Log error, mark task as failed, evaluate if plan can continue

4. **API Errors**: External service unavailable or returns error
   - Response: Retry with backoff, if persistent failure, mark task failed

5. **Critical Errors**: System-level failures
   - Response: Abort execution, save state, notify user with full context

### Error Handling Strategy

```typescript
class ErrorHandler {
  handle(error: Error, context: ErrorContext): ErrorResponse {
    // Categorize error
    const category = this.categorize(error);
    
    // Log with full context
    this.log(category, error, context);
    
    // Determine if recoverable
    if (this.isRecoverable(category)) {
      return this.createRetryResponse(error, context);
    }
    
    // Determine if plan can continue
    if (this.canContinue(category, context)) {
      return this.createContinueResponse(error, context);
    }
    
    // Must abort
    return this.createAbortResponse(error, context);
  }
}
```

## Testing Strategy

### Unit Testing

We'll use **Jest** as our testing framework for its simplicity and excellent TypeScript support.

Unit tests will cover:
- Individual parser functions (entity extraction, time resolution)
- Task planner logic (task generation, dependency calculation)
- Agent action methods (query building, message formatting)
- Error handling paths
- Configuration validation

Example unit test structure:
```typescript
describe('GoalParser', () => {
  it('should extract time ranges from relative dates', () => {
    const parser = new GoalParser();
    const goal = parser.parse('Follow up with leads from last week');
    expect(goal.entities.timeRange).toBeDefined();
    expect(goal.entities.timeRange.start).toBeInstanceOf(Date);
  });
});
```

### Property-Based Testing

We'll use **fast-check** for property-based testing in TypeScript.

**Configuration**: Each property test will run a minimum of 100 iterations to ensure thorough coverage of the input space.

**Tagging**: Each property-based test will include a comment with this format:
`// Feature: project-maestro, Property {number}: {property_text}`

**Implementation**: Each correctness property from this design document will be implemented as a single property-based test.

Property tests will verify:
- Parser behavior across random goal strings
- Task ordering respects all dependency graphs
- Agent execution handles all valid task types
- Error handling works for all error categories
- Status transitions follow valid state machines
- Reports include all required data regardless of execution path

Example property test structure:
```typescript
// Feature: project-maestro, Property 7: Dependency ordering
describe('Property: Dependency ordering', () => {
  it('should never execute tasks before their dependencies complete', () => {
    fc.assert(
      fc.property(
        fc.array(taskArbitrary()),  // Generate random task graphs
        async (tasks) => {
          const plan = { goalId: 'test', tasks, createdAt: new Date() };
          const orchestrator = new Orchestrator(mockAgents);
          
          const executionOrder: string[] = [];
          // Track execution order
          
          await orchestrator.execute(plan);
          
          // Verify: for each task, all dependencies executed before it
          tasks.forEach(task => {
            const taskIndex = executionOrder.indexOf(task.id);
            task.dependsOn.forEach(depId => {
              const depIndex = executionOrder.indexOf(depId);
              expect(depIndex).toBeLessThan(taskIndex);
            });
          });
        }
      ),
      { numRuns: 100 }
    );
  });
});
```

### Integration Testing

Integration tests will verify:
- End-to-end goal execution with mocked APIs
- Agent coordination through the orchestrator
- Error recovery across component boundaries
- Report generation from real execution traces

### Test Data Generators

For property-based testing, we'll create smart generators:

```typescript
// Generate valid task graphs with realistic dependencies
function taskArbitrary(): fc.Arbitrary<Task> {
  return fc.record({
    id: fc.uuid(),
    agentType: fc.constantFrom('sales', 'marketing', 'comms', 'dev'),
    action: fc.string(),
    parameters: fc.dictionary(fc.string(), fc.anything()),
    dependsOn: fc.array(fc.uuid(), { maxLength: 3 }),
    status: fc.constant('pending' as const)
  });
}

// Generate realistic goal strings
function goalArbitrary(): fc.Arbitrary<string> {
  return fc.oneof(
    fc.constant('Follow up with hot leads from last week'),
    fc.constant('Send monthly newsletter to active customers'),
    fc.constant('Create report on Q4 sales performance'),
    // ... more realistic patterns
  );
}
```

## Implementation Notes

### Technology Stack

- **Language**: Python 3.10+ (for readability and rich ecosystem)
- **Web Framework**: Django 4.2+ (for API, admin interface, and data persistence)
- **API Layer**: Django REST Framework (for REST/GraphQL endpoints)
- **Orchestration**: LangChain (for goal interpretation and agent coordination)
- **Testing**: pytest + pytest-django + Hypothesis (property-based testing)
- **API Clients**: 
  - Salesforce: simple-salesforce
  - HubSpot: hubspot-api-client
  - Slack: slack-sdk
  - Jira: jira (atlassian-python-api)
- **Async Support**: Django async views + asyncio
- **Logging**: structlog (structured logging)
- **Configuration**: django-environ + pydantic (for config validation)
- **Database**: PostgreSQL (for execution history and configuration)

### Code Organization

```
project_maestro/          # Django project root
├── manage.py
├── config/               # Django settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── maestro/              # Main Django app
│   ├── __init__.py
│   ├── models.py         # Django models for persistence
│   ├── admin.py          # Django admin configuration
│   ├── views.py          # API views
│   ├── serializers.py    # DRF serializers
│   └── urls.py
├── core/                 # Core orchestration logic
│   ├── __init__.py
│   ├── goal_parser.py
│   ├── task_planner.py
│   ├── orchestrator.py
│   └── error_handler.py
├── agents/               # Specialized agents
│   ├── __init__.py
│   ├── base_agent.py
│   ├── sales_agent.py
│   ├── marketing_agent.py
│   ├── comms_agent.py
│   └── dev_agent.py
├── integrations/         # External API clients
│   ├── __init__.py
│   ├── salesforce_client.py
│   ├── hubspot_client.py
│   ├── slack_client.py
│   └── jira_client.py
└── utils/
    ├── __init__.py
    ├── logger.py
    ├── crypto.py
    └── retry.py

tests/
├── unit/
│   ├── test_goal_parser.py
│   ├── test_task_planner.py
│   ├── test_models.py
│   └── agents/
├── property/
│   ├── test_parsing_properties.py
│   ├── test_orchestration_properties.py
│   └── test_agent_properties.py
└── integration/
    └── test_end_to_end.py
```

### Simplicity Guidelines

1. **Explicit over implicit**: Name things clearly, avoid magic
2. **Flat over nested**: Minimize nesting depth, extract functions
3. **Synchronous when possible**: Use async only when necessary
4. **Fail fast**: Validate inputs early, throw clear errors
5. **Log everything**: Every decision point should be logged
6. **No clever tricks**: Code should be boring and obvious

### Example: Simple, Readable Code

```typescript
// GOOD: Clear, explicit, easy to understand
async function executeTask(task: Task, agents: AgentMap): Promise<TaskResult> {
  const agent = agents.get(task.agentType);
  
  if (!agent) {
    throw new Error(`No agent found for type: ${task.agentType}`);
  }
  
  logger.info(`Starting task ${task.id} with ${task.agentType}`);
  
  try {
    const result = await agent.executeTask(task, {});
    logger.info(`Task ${task.id} completed successfully`);
    return { success: true, data: result };
  } catch (error) {
    logger.error(`Task ${task.id} failed: ${error.message}`);
    return { success: false, error: error.message };
  }
}

// BAD: Too clever, hard to follow
const execTask = (t, a) => a.get(t.agentType)?.executeTask(t, {})
  .then(r => ({ success: true, data: r }))
  .catch(e => ({ success: false, error: e.message }));
```

## Security Considerations

1. **Credential Storage**: All API credentials encrypted with AES-256
2. **Credential Access**: Credentials only decrypted in memory when needed
3. **Logging**: Sensitive data (credentials, PII) never logged
4. **API Communication**: All external API calls over HTTPS
5. **Input Validation**: All user inputs sanitized before processing
6. **Rate Limiting**: Respect API rate limits to avoid service disruption

## Performance Considerations

1. **Concurrent Execution**: Independent tasks run in parallel
2. **Connection Pooling**: Reuse API connections when possible
3. **Caching**: Cache agent configurations and API metadata
4. **Timeouts**: All API calls have reasonable timeouts
5. **Backpressure**: Limit concurrent API calls to avoid overwhelming services

## Future Enhancements

1. **Learning**: Track which task patterns work best for different goals
2. **More Agents**: Add agents for other platforms (GitHub, Google Workspace, etc.)
3. **Natural Language Reporting**: Generate human-readable summaries
4. **Scheduling**: Support recurring goals and scheduled execution
5. **Webhooks**: Allow external systems to trigger goals
6. **UI Dashboard**: Visual interface for monitoring and configuration
