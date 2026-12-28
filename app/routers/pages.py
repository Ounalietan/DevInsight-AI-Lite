"""Browser pages: routes that answer with HTML built from Jinja2 templates."""

from typing import Annotated
from urllib.parse import urlencode

from fastapi import APIRouter, Query, Request
from fastapi.responses import HTMLResponse

from app.deps import DbSession
from app.schemas import IssueFilters
from app.services import issues as issue_service
from app.services import projects as project_service
from app.services import users as user_service
from app.templating import templates

router = APIRouter(include_in_schema=False)

FLASH_MESSAGES = {
    "created": "The issue was created.",
    "updated": "The issue was updated.",
    "deleted": "The issue was deleted.",
    "project_created": "The project was created.",
}
@router.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: DbSession):
    return templates.TemplateResponse(
        request,
        "dashboard.html",
        {
            "projects": project_service.list_projects(db),
            "stats": issue_service.get_stats(db),
        },
    )
@router.get("/issues", response_class=HTMLResponse)
def issue_list(
    request: Request,
    db: DbSession,
    filters: Annotated[IssueFilters, Query()],
    msg: str = "",
):
    issues, total = issue_service.list_issues(db, filters)
    active_filters = {
        name: value
        for name, value in filters.model_dump(exclude={"limit", "offset"}).items()
        if value not in (None, "newest")
    }
    query_string = urlencode(active_filters)
    return templates.TemplateResponse(
        request,
        "issues/list.html",
        {
            "issues": issues,
            "total": total,
            "filters": filters,
            "query_string": query_string,
            "projects": project_service.list_projects(db),
            "flash": FLASH_MESSAGES.get(msg),
        },
    )


@router.get("/issues/{issue_id}", response_class=HTMLResponse)
def issue_detail(request: Request, issue_id: int, db: DbSession, msg: str = ""):
    issue = issue_service.get_issue(db, issue_id)
    return templates.TemplateResponse(
        request,
        "issues/detail.html",
        {
            "issue": issue,
            "transitions": sorted(issue_service.allowed_next_statuses(issue)),
            "users": user_service.list_users(db),
            "flash": FLASH_MESSAGES.get(msg),
        },
    )