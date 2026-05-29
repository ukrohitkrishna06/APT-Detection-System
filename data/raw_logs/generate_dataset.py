import pandas as pd
import numpy as np
import random

users = []

for i in range(200):
    username = f"user{i}"

    attacker = random.choice([0, 1])

    for week in range(1, 9):

        if attacker == 1:
            failed_login_count = random.randint(4, 15)
            new_source_ips = random.randint(2, 8)
            new_processes_started = random.randint(5, 15)
            rare_domain_queries = random.randint(3, 10)
            privilege_escalations = random.randint(1, 5)
            lateral_movement_score = round(random.uniform(0.5, 1.0), 2)
            powershell_exec_count = random.randint(5, 20)
            beaconing_score = round(random.uniform(0.5, 1.0), 2)
            process_tree_change = round(random.uniform(0.4, 1.0), 2)

        else:
            failed_login_count = random.randint(0, 3)
            new_source_ips = random.randint(0, 2)
            new_processes_started = random.randint(0, 4)
            rare_domain_queries = random.randint(0, 2)
            privilege_escalations = random.randint(0, 1)
            lateral_movement_score = round(random.uniform(0.0, 0.3), 2)
            powershell_exec_count = random.randint(0, 3)
            beaconing_score = round(random.uniform(0.0, 0.3), 2)
            process_tree_change = round(random.uniform(0.0, 0.3), 2)

        users.append({
            "username": username,
            "week": f"2026-W{week}",
            "failed_login_count": failed_login_count,
            "new_source_ips": new_source_ips,
            "new_processes_started": new_processes_started,
            "rare_domain_queries": rare_domain_queries,
            "privilege_escalations": privilege_escalations,
            "lateral_movement_score": lateral_movement_score,
            "powershell_exec_count": powershell_exec_count,
            "beaconing_score": beaconing_score,
            "process_tree_change": process_tree_change,
            "is_attacker": attacker
        })


df = pd.DataFrame(users)

output_path = "data/processed/weekly_features_large.csv"

df.to_csv(output_path, index=False)

print(f"Large dataset saved to: {output_path}")
print(f"Total records: {len(df)}")