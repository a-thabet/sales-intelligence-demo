from fastapi import FastAPI
from backend.data.projects import projects
from backend.services.scoring import score_project
from backend.services.feedback import add_feedback

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Sales Intelligence API running 🚀"}


@app.get("/projects")
def get_projects(location: str = None):
    result = []

    for p in projects:
        # optional filtering
        if location and p["location"] != location:
            continue

        p_copy = p.copy()
        p_copy["score"] = score_project(p)
        result.append(p_copy)

    return result


@app.get("/top")
def top_projects():
    scored = []

    for p in projects:
        p_copy = p.copy()
        p_copy["score"] = score_project(p)
        scored.append(p_copy)

    # sort by score descending
    scored.sort(key=lambda x: x["score"], reverse=True)

    return scored[:3]


@app.post("/feedback")
def feedback(project_id: int, outcome: str):
    add_feedback(project_id, outcome)
    return {"status": "saved", "project_id": project_id, "outcome": outcome}