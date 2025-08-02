import csv
import os
from datetime import date

class FitnessTracker:
    """
    A simple class to track fitness activities like workouts and calories.
    """
    def __init__(self, user_name, filename="fitness_log.csv"):
        """Initializes the tracker for a specific user."""
        self.user_name = user_name
        self.filename = f"{user_name}_{filename}"
        self.activities = self.load_activities()

    def log_activity(self, activity_type, duration_minutes, calories_burned):
        """Logs a new fitness activity."""
        today = date.today().strftime("%Y-%m-%d")
        activity_record = {
            "date": today,
            "activity_type": activity_type,
            "duration_minutes": duration_minutes,
            "calories_burned": calories_burned
        }
        self.activities.append(activity_record)
        print(f"Logged: {activity_type} for {duration_minutes} minutes.")

    def calculate_total_calories(self):
        """Calculates the total calories burned from all logged activities."""
        total_calories = sum(activity['calories_burned'] for activity in self.activities)
        return total_calories

    def save_activities(self):
        """Saves all logged activities to a CSV file."""
        if not self.activities:
            return 

        headers = self.activities[0].keys()
        
        with open(self.filename, 'w', newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=headers)
            writer.writeheader()
            writer.writerows(self.activities)
        print(f"Data saved successfully to {self.filename}")

    def load_activities(self):
        """Loads activities from the CSV file if it exists."""
        if not os.path.exists(self.filename):
            return []
        
        with open(self.filename, 'r', newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            
            loaded_activities = []
            for row in reader:
                row['duration_minutes'] = int(row['duration_minutes'])
                row['calories_burned'] = int(row['calories_burned'])
                loaded_activities.append(row)
            return loaded_activities


if __name__ == "__main__":
    # 1. Create a tracker instance for a user
    my_tracker = FitnessTracker(user_name="Alex")

    # 2. Log some activities
    my_tracker.log_activity(activity_type="Running", duration_minutes=30, calories_burned=300)
    my_tracker.log_activity(activity_type="Weightlifting", duration_minutes=45, calories_burned=200)

    # 3. Get a summary
    total_cals = my_tracker.calculate_total_calories()
    print(f"\nTotal calories burned by {my_tracker.user_name}: {total_cals} kcal")

    # 4. Save the progress to a file
    my_tracker.save_activities()
