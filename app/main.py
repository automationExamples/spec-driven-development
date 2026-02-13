from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Any
from uuid import uuid4

from fastapi import FastAPI, Query, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator


class Status(str, Enum):
    draft = "draft"
    ready = "ready"
    deprecated = "deprecated"


class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class TestCaseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    description: str = Field(default="", max_length=2000)
    steps: list[str] = Field(min_length=1, max_length=20)
    expectedResult: str = Field(min_length=1, max_length=1000)
    status: Status = Status.draft
    priority: Priority = Priority.medium
    tags: list[str] = Field(default_factory=list, max_length=10)

    @field_validator("title", "expectedResult", mode="before")
    @classmethod
    def strip_required_strings(cls, value: Any) -> Any:
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("description", mode="before")
    @classmethod
    def normalize_description(cls, value: Any) -> Any:
        if value is None:
            return ""
        if isinstance(value, str):
            return value.strip()
        return value

    @field_validator("steps", mode="before")
    @classmethod
    def normalize_steps(cls, value: Any) -> Any:
        if not isinstance(value, list):
            return value
        return [item.strip() if isinstance(item, str) else item for item in value]

    @field_validator("steps")
    @classmethod
    def validate_steps(cls, value: list[str]) -> list[str]:
        for step in value:
            if not isinstance(step, str):
                raise ValueError("Each step must be a string")
            if len(step) < 1 or len(step) > 500:
                raise ValueError("Each step must be 1-500 characters")
        return value

    @field_validator("tags", mode="before")
    @classmethod
    def normalize_tags(cls, value: Any) -> Any:
        if value is None:
            return []
        if not isinstance(value, list):
            return value
        return [item.strip().lower() if isinstance(item, str) else item for item in value]

    @field_validator("tags")
    @classmethod
    def validate_tags(cls, value: list[str]) -> list[str]:
        for tag in value:
            if not isinstance(tag, str):
                raise ValueError("Each tag must be a string")
            if len(tag) < 1:
                raise ValueError("Tags cannot be empty")
        return value


class TestCase(BaseModel):
    id: str
    title: str
    description: str
    steps: list[str]
    expectedResult: str
    status: Status
    priority: Priority
    tags: list[str]
    createdAt: str
    updatedAt: str


class InMemoryStore:
    def __init__(self) -> None:
        self._items: dict[str, TestCase] = {}

    def create(self, payload: TestCaseCreate) -> TestCase:
        now = datetime.now(timezone.utc).isoformat()
        item = TestCase(
            id=str(uuid4()),
            title=payload.title,
            description=payload.description,
            steps=payload.steps,
            expectedResult=payload.expectedResult,
            status=payload.status,
            priority=payload.priority,
            tags=payload.tags,
            createdAt=now,
            updatedAt=now,
        )
        self._items[item.id] = item
        return item

    def get(self, test_case_id: str) -> TestCase | None:
        return self._items.get(test_case_id)

    def list(
        self,
        status: Status | None = None,
        priority: Priority | None = None,
        tag: str | None = None,
        q: str | None = None,
    ) -> list[TestCase]:
        filtered = list(self._items.values())

        if status is not None:
            filtered = [item for item in filtered if item.status == status]

        if priority is not None:
            filtered = [item for item in filtered if item.priority == priority]

        if tag is not None:
            normalized_tag = tag.strip().lower()
            filtered = [item for item in filtered if normalized_tag in item.tags]

        if q is not None:
            q_lower = q.lower()
            filtered = [
                item
                for item in filtered
                if q_lower in item.title.lower() or q_lower in item.description.lower()
            ]

        # Deterministic descending sort by createdAt, then ID for tie breaks.
        filtered.sort(key=lambda item: (item.createdAt, item.id), reverse=True)
        return filtered


app = FastAPI()
app.state.store = InMemoryStore()


@app.exception_handler(RequestValidationError)
async def request_validation_exception_handler(
    _request: Request, exc: RequestValidationError
) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Invalid request",
                "details": jsonable_encoder(exc.errors()),
            }
        },
    )


@app.get("/health")
def health() -> dict[str, bool]:
    return {"ok": True}


@app.post("/testcases", status_code=201, response_model=TestCase)
def create_test_case(payload: TestCaseCreate) -> TestCase:
    return app.state.store.create(payload)


@app.get("/testcases/{test_case_id}", response_model=TestCase)
def get_test_case(test_case_id: str) -> TestCase:
    item = app.state.store.get(test_case_id)
    if item is None:
        return JSONResponse(
            status_code=404,
            content={"error": {"code": "NOT_FOUND", "message": "TestCase not found"}},
        )
    return item


@app.get("/testcases")
def list_test_cases(
    status: Status | None = Query(default=None),
    priority: Priority | None = Query(default=None),
    tag: str | None = Query(default=None),
    q: str | None = Query(default=None),
) -> dict[str, Any]:
    items = app.state.store.list(status=status, priority=priority, tag=tag, q=q)
    return {"items": items, "count": len(items)}
