def calculate_performance(attendance, projectsCompleted, experience, leave):

    # ---- Input validation ----
    if not (0 <= attendance <= 100):
        return None, "Attendance must be between 0 and 100"

    if not (0 <= projectsCompleted <= 35):
        return None, "Projects must be between 0 and 30"

    if not (0 <= experience <= 20):
        return None, "Experience must be between 0 and 20 years"

    if not (0 <= leave <= 31):
        return None, "Leave must be between 0 and 31"


    # ---- Normalize values ----
    project_score = (projectsCompleted / 35) * 100
    experience_score = (experience / 20) * 100
    leave_penalty = (leave / 31) * 100


    # ---- Score calculation ----
    score = (
        attendance * 0.4 +
        project_score * 0.3 +
        experience_score * 0.2 -
        leave_penalty * 0.1
    )


    # Limit score
    score = max(0, min(score, 100))


    # ---- Prediction ----
    if score > 80:
        result = "Excellent"
    elif score > 60:
        result = "Good"
    else:
        result = "Needs Improvement"


    return round(score, 2), result