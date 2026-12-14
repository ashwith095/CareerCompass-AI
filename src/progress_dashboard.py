
def calculate_progress_summary(roadmap, saved_progress):
    """
    Calculate overall and skill-wise learning progress.
    """

    total_topics = 0
    completed_topics = 0
    skill_details = []

    for item in roadmap:

        skill = item["skill"]
        topics = item["topics"]

        skill_total = len(topics)
        skill_completed = 0

        for index, topic in enumerate(topics):

            topic_key = f"{skill}_{index}_{topic}"

            if saved_progress.get(topic_key, False):
                skill_completed += 1

        total_topics += skill_total
        completed_topics += skill_completed

        remaining = skill_total - skill_completed

        if skill_total > 0:
            skill_percentage = round(
                skill_completed / skill_total * 100,
                1
            )
        else:
            skill_percentage = 0

        skill_details.append({
            "skill": skill,
            "total": skill_total,
            "completed": skill_completed,
            "remaining": remaining,
            "percentage": skill_percentage
        })

    remaining_topics = total_topics - completed_topics

    if total_topics > 0:
        overall_percentage = round(
            completed_topics / total_topics * 100,
            1
        )
    else:
        overall_percentage = 0

    return {
        "total_topics": total_topics,
        "completed_topics": completed_topics,
        "remaining_topics": remaining_topics,
        "overall_percentage": overall_percentage,
        "skill_details": skill_details
    }
