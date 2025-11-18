"""
Pydantic models for type validation in Project Maestro.
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Any, Literal
from enum import Enum


# Enums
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


class ExecutionStatus(str, Enum):
    SUCCESS = "success"
    PARTIAL_SUCCESS = "partial_success"
    FAILED = "failed"


class CredentialType(str, Enum):
    OAUTH = "oauth"
    API_KEY = "api_key"
    BASIC = "basic"


# Goal Parser Models
class TimeRange(BaseModel):
    start: datetime
    end: datetime


class GoalEntities(BaseModel):
    time_range: Optional[TimeRange] = None
    target_audience: Optional[str] = None
    actions: list[str] = Field(default_factory=list)


class ParsedGoal(BaseModel):
    original_text: str
    intent: str
    entities: GoalEntities
    confidence: float = Field(ge=0.0, le=1.0)
    ambiguities: list[str] = Field(default_factory=list)


# Task Planner Models
class Task(BaseModel):
    id: str
    agent_type: AgentType
    action: str
    parameters: dict[str, Any] = Field(default_factory=dict)
    depends_on: list[str] = Field(default_factory=list)
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[Any] = None
    error: Optional[str] = None


class ExecutionPlan(BaseModel):
    goal_id: str
    tasks: list[Task]
    created_at: datetime = Field(default_factory=datetime.utcnow)


# Orchestrator Models
class ExecutionContext(BaseModel):
    plan_id: str
    completed_tasks: dict[str, Any] = Field(default_factory=dict)
    running_tasks: set[str] = Field(default_factory=set)
    failed_tasks: dict[str, str] = Field(default_factory=dict)
    
    class Config:
        # Allow set type in pydantic
        arbitrary_types_allowed = True


# Configuration Models
class Credentials(BaseModel):
    type: CredentialType
    value: str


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


# Report Models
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
