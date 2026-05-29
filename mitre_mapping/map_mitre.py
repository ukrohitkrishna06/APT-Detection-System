def map_to_mitre(features):
    stages = []

    if features["failed_login_count"] > 3:
        stages.append("Initial Access")

    if features["powershell_exec_count"] > 5:
        stages.append("Execution")

    if features["privilege_escalations"] > 0:
        stages.append("Privilege Escalation")

    if features["lateral_movement_score"] > 0.3:
        stages.append("Lateral Movement")

    if features["process_tree_change"] > 0.3:
        stages.append("Persistence")

    return list(set(stages))