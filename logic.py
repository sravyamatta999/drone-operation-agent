import pandas as pd
#Data load
pilots = pd.read_csv("pilot_roster.csv")
missions = pd.read_csv("missions.csv")
drones = pd.read_csv("drone_fleet.csv")
def find_matching_resources(project_id):

    mission = missions[missions["project_id"] == project_id]

    if mission.empty:
        return "Project not found."

    required_skill = mission.iloc[0]["required_skills"]
    location = mission.iloc[0]["location"]
    #pilot
    pilot_matches = pilots[
        (pilots["skills"].str.contains(required_skill, case=False)) &
        (pilots["location"] == location)
    ]

    available_pilots = pilot_matches[
        pilot_matches["status"].str.lower() == "available"
    ]

    # Drone
    drone_matches = drones[
        (drones["capabilities"].str.contains(required_skill, case=False)) &
        (drones["location"] == location)
    ]

    available_drones = drone_matches[
        drone_matches["status"].str.lower() == "available"
    ]

    #This section is for warnings which reflects in the app
    warnings = []

    if available_pilots.empty:
        warnings.append("⚠️ No available pilot matches requirements.")

    if available_drones.empty:
        warnings.append("⚠️ No available drone matches requirements.")

    return {
        "pilots": available_pilots,
        "drones": available_drones,
        "warnings": warnings
    }



def assign_pilot_to_project(project_id):

    
    global pilots
    pilots = pd.read_csv("pilot_roster.csv")

    mission = missions[missions["project_id"] == project_id]

    if mission.empty:
        return "Project not found."

    required_skill = mission.iloc[0]["required_skills"]
    location = mission.iloc[0]["location"]
    priority = mission.iloc[0]["priority"]

    
    available_matches = pilots[
        (pilots["skills"].str.contains(required_skill, case=False)) &
        (pilots["location"] == location) &
        (pilots["status"].str.lower() == "available")
    ]

    if not available_matches.empty:

        pilot_index = available_matches.index[0]

        pilots.loc[pilot_index, "status"] = "Assigned"
        pilots.loc[pilot_index, "current_assignment"] = project_id

        pilots.to_csv("pilot_roster.csv", index=False)

        return f"✅ Pilot {pilots.loc[pilot_index, 'name']} assigned to {project_id}"

   
    if priority.lower() == "urgent":

        reassignment_matches = pilots[
            (pilots["skills"].str.contains(required_skill, case=False)) &
            (pilots["location"] == location)
        ]

        if reassignment_matches.empty:
            return "⚠️ No pilot available even for urgent reassignment."

        pilot_index = reassignment_matches.index[0]
        old_project = pilots.loc[pilot_index, "current_assignment"]

        pilots.loc[pilot_index, "current_assignment"] = project_id
        pilots.loc[pilot_index, "status"] = "Assigned"

        pilots.to_csv("pilot_roster.csv", index=False)

        return (
            f"🚨 Urgent reassignment!\n"
            f"Pilot {pilots.loc[pilot_index, 'name']} moved from "
            f"{old_project} to {project_id}"
        )

    return "No pilot available to assign."
