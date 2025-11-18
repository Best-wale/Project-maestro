"""
Pytest configuration and fixtures for Project Maestro.
"""
import pytest
from hypothesis import settings, Verbosity

# Configure Hypothesis
settings.register_profile("default", max_examples=100, verbosity=Verbosity.normal)
settings.register_profile("ci", max_examples=1000, verbosity=Verbosity.verbose)
settings.load_profile("default")


@pytest.fixture
def sample_goal_text():
    """Sample goal text for testing"""
    return "Follow up with hot leads from last week"


@pytest.fixture
def sample_parsed_goal():
    """Sample parsed goal for testing"""
    from core.models import ParsedGoal, GoalEntities
    return ParsedGoal(
        original_text="Follow up with hot leads from last week",
        intent="follow_up",
        entities=GoalEntities(
            target_audience="hot leads",
            actions=["query", "email"]
        ),
        confidence=0.9,
        ambiguities=[]
    )


@pytest.fixture
def sample_task():
    """Sample task for testing"""
    from core.models import Task, AgentType, TaskStatus
    return Task(
        id="task-1",
        agent_type=AgentType.SALES,
        action="query_leads",
        parameters={"status": "hot"},
        depends_on=[],
        status=TaskStatus.PENDING
    )


@pytest.fixture
def sample_execution_plan(sample_task):
    """Sample execution plan for testing"""
    from core.models import ExecutionPlan
    from datetime import datetime
    return ExecutionPlan(
        goal_id="goal-1",
        tasks=[sample_task],
        created_at=datetime.utcnow()
    )
