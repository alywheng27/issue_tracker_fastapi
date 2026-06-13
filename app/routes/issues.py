from fastapi import APIRouter, HTTPException, status
import uuid
from app.schemas import IssueCreate, IssueUpdate, IssueOut, IssueStatus
from app.storage import load_issues, save_issues

router = APIRouter(prefix="/api/v1/issues", tags=["issues"])


@router.get("/", response_model=list[IssueOut])
async def get_issues():
    """Retrieve all issues"""
    issues = load_issues()
    return issues


@router.get("/{issue_id}", response_model=IssueOut)
def get_issue(issue_id: str):
    """Retrieve a specific issue by ID"""

    issues = load_issues()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.post("/", response_model=IssueOut, status_code=status.HTTP_201_CREATED)
def create_issue(payload: IssueCreate):
    """Create a new issue"""

    issues = load_issues()
    new_issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority,
        "status": IssueStatus.open,
    }

    issues.append(new_issue)
    save_issues(issues)
    return new_issue


@router.put("{issue_id}", response_model=IssueOut)
def update_issue(issue_id: str, payload: IssueUpdate):
    """Update an existing issue"""

    issues = load_issues()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            updated_issue = issue.copy()
            if payload.title is not None:
                updated_issue["title"] = payload.title
            if payload.description is not None:
                updated_issue["description"] = payload.description
            if payload.priority is not None:
                updated_issue["priority"] = payload.priority
            if payload.status is not None:
                updated_issue["status"] = payload.status
            issues[index] = updated_issue
            save_issues(issues)
            return updated_issue

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")


@router.delete("{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: str):
    """Delete an issue ID"""
    issues = load_issues()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            issues.pop(index)
            save_issues(issues)
            return

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Issue not found")
