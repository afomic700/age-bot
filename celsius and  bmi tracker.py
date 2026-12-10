import os
import shutil
from datetime import date

def organize_screenshots(folder):
    today = date.today()
    week_folder = f"Week_{today.isocalendar()[1]}"
    os.makedirs(week_folder, exist_ok=True)

    for file in os.listdir(folder):
        if file.endswith(".png") or file.endswith(".jpg"):
            if "instagram" in file.lower():
                dest = os.path.join(week_folder, "Instagram")
            elif "facebook" in file.lower():
                dest = os.path.join(week_folder, "Facebook")
            elif "x" in file.lower():
                dest = os.path.join(week_folder, "X")
            else:
                dest = os.path.join(week_folder, "Other")

            os.makedirs(dest, exist_ok=True)
            shutil.move(os.path.join(folder, file), os.path.join(dest, file))

organize_screenshots("screenshots")
