def score_project(project):
    score = 0

    if project["location"] == "Berlin":
        score += 2
    if project["type"] == "Healthcare":
        score += 3

    return score