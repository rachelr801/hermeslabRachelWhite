### INF601 - Advanced Programming in Python
### Rachel White
### Hermes Lab
 
 
# Hermes Agent Automation Project
 
A project to explore how Hermes Agent can complete multi-step automation tasks, organize files process data, and use a reusable skill.
 
## Description
 
This project demonstrates the use of Hermes Agent as a persistent AI agent that complete multi-step tasks through tools and automation. The agent was configured on a course server and accessed through Telegram and SSH.

Three automation tasks were completed: organizing files by extension, calculating student grades using Python and CSV files, and combining school, work and personal notes into one organized document. A reusable file organizer skill was created to allow the agent to perform similar file organization tasks in different directories.

The project demonstrates an agent workflow in which a goal is provided, the agent uses tools to complete the requested operations, and the results are reviewed and verified by the user.
 
## Getting Started
 
### Dependencies
 
The following tools and software were used:

* Python 3.11 or newer
* Hermes Agent configured on the course server
* Telegram account for communicating with the Hermes bot
* SSH client for connecting to the course server
* Git and GitHub for version control
* Windows 10 or newer
* Python standard library modules, including csv and os

No additional Python packages were required for the student grade calculator.
 
### Installing
 
* Clone the GitHub repository: git clone https://github.com/rachelr801/hermeslabRachelWhite.git

* Navigate into the project directory:
cd hermeslabRachelWhite

* Connect to the course server using SSH:
ssh hermes@209.114.126.91 -p 2220

* The Hermes Agent environment must be configured on the course server.
* The Telegram bot must be connected to the Hermes Agent.
* The reusable skill is located in skill/file-organizer/SKILL.md.
* The completed automation task files are stored in the runs/ directory.
 
### Executing program
 
The project contains three completed automation tasks.

Task 1: File Organizer

* Organizes files into folders based on their extensions.
* Creates folders for PDFs, text files, images, and CSV files.
* Generates a summary and verification files.

Server project directory:

cd /opt/data/hermes-lab/file-organizer

Task 2: Student Grade Calculator

* Uses a CSV file containing 10 fictional students.
* Calculates the average of three assignment grades for each student.
* Assigns letter grades using the following scale:
  * A: 90 or higher
  * B: 80–89
  * C: 70–79
  * D: 60–69
  * F: Below 60
* Generates grades_report.csv and summary.md.

Run the program:

cd /opt/data/hermes-lab/grade-calculator
python3 grade_calculator.py

Task 3: Notes Organizer

* Reads school, work, and personal notes from three separate text files.
* Combines the notes into one Markdown document.
* Removes duplicate notes while preserving unique information.
* Generates a summary and verification report.

Server project directory:

cd /opt/data/hermes-lab/notes-organizer

Reusable File Organizer Skill

The reusable skill is stored at:

skill/file-organizer/SKILL.md

It provides instructions for inspecting files, identifying extensions, creating folders, moving files safely, generating summaries, and verifying the results.

## Help
 
Some common issues encountered during the project include:
* SSH connection problems: Verify the server address, port, and connection details provided by the instructor.
* Python syntax errors: Review the Python script and correct any indentation or string formatting issues before running it again.
* Incorrect CSV results: Check that the input file contains the expected number of students and that the output file is regenerated after changes.
* File organization problems: Verify that the correct source directory is being used and that existing files are not overwritten.
* Git problems: Use git status to check repository changes before committing.

To check the Python version:

python3 --version

To check the current Git status:

git status
 
## Authors
 
Rachel White

## Version History
 
* 0.1
    * Initial Release
 
## License
 
No specific open-source license has been selected for this project.
 
## Acknowledgments
* Hermes Agent for providing the agent environment and automation capabilities.
* Python documentation for guidance on Python programming and CSV processing.
* GitHub for repository hosting and version control.

## AI Usage
Hermes Agent was used to assist with completing the three automation tasks and creating the reusable file-organizer skill. I provided the task instructions, reviewed the agent's actions, inspected the generated files, and provided additional instructions when corrections were necessary.

AI assistance was used for file organization, Python script creation and debugging, CSV data processing, note organization, and documentation. I reviewed the results and verified the generated outputs before committing the project files to GitHub.
