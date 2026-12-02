import os
import subprocess


SIGMA_SUFFIX = "___Sigma_Web_Development_Course___Tutorial_"

files = os.listdir("videos")
for file in files:
    tutorial_number = file.split("(")[0].split("#")[-1]
    file_name = file.split("(")[0].split("#")[0].strip().replace(" ", "_").replace("-", "_")
    file_name = file_name.replace(SIGMA_SUFFIX, "")
    print(tutorial_number, file_name)
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{tutorial_number}_{file_name}.mp3"])



# Your_First_HTML_Website___Sigma_Web_Development_Course_-_Tutorial_#2(0).mp4