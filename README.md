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

Transcript: [runs/file-organizer/transcript.md](runs/file-organizer/transcript.md)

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

Transcript: [runs/grade-calculator/transcript.md](runs/grade-calculator/transcript.md)

Task 3: Notes Organizer

* Reads school, work, and personal notes from three separate text files.
* Combines the notes into one Markdown document.
* Removes duplicate notes while preserving unique information.
* Generates a summary and verification report.

Server project directory:

cd /opt/data/hermes-lab/notes-organizer

Transcript: [runs/notes-organizer/transcript.md](runs/notes-organizer/transcript.md)

Reusable File Organizer Skill

The reusable skill is stored at:

skill/file-organizer/SKILL.md

It provides instructions for inspecting files, identifying extensions, creating folders, moving files safely, generating summaries, and verifying the results.

Transcript of building and then invoking the skill in a fresh conversation: [runs/skill-test/transcript.md](runs/skill-test/transcript.md)

## How I Directed the Agent

Each task started as a single Telegram message describing the goal, the exact file paths, and the deliverables I expected (specific filenames, data formats, verification steps). From there the loop was: agent proposes a plan → agent runs shell/file/Python tool calls on the server → agent reports back what it did → I check the actual file contents (not just the agent's summary) before accepting the task as done.

That review step mattered. In the grade-calculator task the agent's first `grade_calculator.py` had an unterminated f-string, caught and partially fixed, then a second markdown-table syntax error, fixed on a second pass. After that, the agent's own fictional `students.csv` data didn't settle on exactly 10 students, so I replaced its guesswork with an exact 10-row dataset and told it precisely which four fictional students to remove, then had it re-run the script and show me the regenerated files before I accepted the result. In the skill-building task, the first `SKILL.md` the agent wrote used `title`/`author`/`version` frontmatter instead of the `name`/`description` format the assignment requires — I had to check the raw file against the spec and correct it. Full detail and quoted exchanges are in each task's `transcript.md` under `runs/`.

A recurring harness-level problem, separate from the model's own mistakes: several sessions hit "Context length exceeded: max compression attempts (3) reached" mid-task and had to be reset with `/new`, which meant re-sending the same prompt and, in the notes-organizer task, verifying the result directly on the server because the bot's own completion message never made it back through Telegram.

## Hermes vs. Claude Code

Both are harnesses around a model: a loop where the model proposes tool calls, something executes them, and results come back for the model to act on. Working with Hermes over Telegram/SSH felt similar to Claude Code in the basics — I gave a goal, watched it plan and run shell/file/Python tool calls, and corrected it when the output was wrong, the same propose → execute → review cycle from the agentic unit.

What differed:

* **Persistent memory.** Hermes's state lives in its container (`/opt/data`) and survives between my sessions and even between `/new` resets — the skill I built stayed available days later. Claude Code's memory is scoped to the project directory and whatever I explicitly save; there's no always-on container identity carrying state forward the way Hermes's does.
* **Access channel.** I could reach Hermes from my phone over Telegram, not just a terminal — genuinely useful for triggering or checking on a task away from a keyboard. Claude Code is terminal/IDE-bound.
* **Who controls the environment.** Hermes runs on a shared course server I don't administer, on a smaller shared model (`hermes-3-llama-3.1-8b`) with a 65K-token context window that got compressed and reset multiple times during this lab, costing me completed work. Claude Code runs against a much larger-context model and (in this setup) a local or fully-mine environment, so I never lost an in-progress task to a context ceiling.
* **Tool structure.** Claude Code's tools (Read/Edit/Bash/etc.) have fixed, predictable schemas. Hermes leaned more on the model writing and running its own shell commands and Python ad hoc — which is exactly why the grade-calculator script needed two rounds of syntax fixes; there was no equivalent of a typed tool call catching the mistake before it ran.

## Final Project Connection

In my Week-13 outline I proposed building an **MCP server** as my agentic requirement. This lab confirms that choice. The clearest evidence is the grade-calculator task: when Hermes was writing ad hoc Python and shell commands from scratch, it introduced real syntax errors (an unterminated f-string, then a broken markdown table) and needed a second user-supplied dataset before the output was trustworthy. An MCP server would replace "the model writes correct code every time" with a fixed, tested tool the model simply calls with structured parameters — removing that whole class of mistake. The skill I built in this lab is reusable, but it's still just instructions in a text file: the model has to re-derive the right frontmatter format and re-interpret the steps each time, which is exactly where it slipped (writing `title`/`author`/`version` frontmatter instead of the required `name`/`description`). An MCP server's interface is enforced by its schema, not by hoping the model remembers the spec. Persistent memory and a shared, resource-constrained server are useful to know about either way, but the reliability gap I actually hit in this lab is the one an MCP server, not another skill, is built to close.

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
