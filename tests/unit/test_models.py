"""
Unit tests for pydantic models.
"""
import pytest
from datetime import datetime
from core.models import (
    ParsedGoal, GoalEntities, Task, ExecutionPlan,
    AgentType, TaskStatus, ExecutionReport, ExecutionStatus,
    TasksSummary, Metrics
)


@pytest.mark.unit
class TestPydanticModels:
    """Test pydantic model validation"""
    
    def test_parsed_goal_creation(self):
        """Test ParsedGoal model can be created with valid data"""
        goal = ParsedGoal(
            original_text="Test goal",
            intent="test",
            entities=GoalEntities(),
            confidence=0.8
        )
        assert goal.original_text == "Test goal"
        assert goal.intent == "test"
        assert goal.confidence == 0.8
        assert goal.ambiguities == []
    
    def test_task_creation(self):
        """Test Task model can be created with valid data"""
        task = Task(
            id="task-1",
            agent_type=AgentType.SALES,
            action="query_leads",
            parameters={"status": "hot"}
        )
        assert task.id == "task-1"
        assert task.agent_type == AgentType.SALES
        assert task.status == TaskStatus.PENDING
        assert task.depends_on == []
    
    def test_execution_plan_creation(self):
        """Test ExecutionPlan model can be created with valid data"""
        task = Task(
            id="task-1",
            agent_type=AgentType.SALES,
            action="query_leads"
        )
        plan = ExecutionPlan(
            goal_id="goal-1",
            tasks=[task]
        )
        assert plan.goal_id == "goal-1"
        assert len(plan.tasks) == 1
        assert isinstance(plan.created_at, datetime)
    
    def test_execution_report_creation(self):
        """Test ExecutionReport model can be created with valid data"""
        report = ExecutionReport(
            goal_id="goal-1",
            original_goal="Test goal",
            start_time=datetime.utcnow(),
            end_time=datetime.utcnow(),
            status=ExecutionStatus.SUCCESS,
            tasks_summary=TasksSummary(total=1, completed=1, failed=0),
            agent_actions=[],
            errors=[],
            metrics=Metrics()
        )
        assert report.goal_id == "goal-1"
        assert report.status == ExecutionStatus.SUCCESS
        assert report.metrics.leads_contacted == 0
