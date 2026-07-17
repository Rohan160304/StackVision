from pydantic import BaseModel


class DashboardResponse(BaseModel):
    total_repositories: int
    total_scans: int
    total_technologies: int