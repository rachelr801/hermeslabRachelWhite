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
 
Clone the GitHub repository:

git clone https://github.com/rachelr801/hermeslabRachelWhite.git

Navigate into the project directory:

cd hermeslabRachelWhite

Connect to the course server using SSH:

ssh hermes@209.114.126.91 -p 2220

The Hermes Agent environment must be configured on the course server.

The Telegram bot must be connected to the Hermes Agent.

The reusable skill is located in skill/file-organizer/SKILL.md.

The completed automation task files are stored in the runs/ directory.


 
### Executing program
 
* How to run the program
* Step-by-step bullets
```
code blocks for commands
```
 
## Help
 
Any advise for common problems or issues.
```
command to run if program contains helper info
```
 
## Authors
 
Contributors names and contact info
 
ex. Dominique Pizzie  
ex. [@DomPizzie](https://twitter.com/dompizzie)
 
## Version History
 
* 0.2
    * Various bug fixes and optimizations
    * See [commit change]() or See [release history]()
* 0.1
    * Initial Release
 
## License
 
This project is licensed under the [NAME HERE] License - see the LICENSE.md file for details
 
## Acknowledgments
 
Inspiration, code snippets, etc.
* [awesome-readme](https://github.com/matiassingers/awesome-readme)
* [PurpleBooth](https://gist.github.com/PurpleBooth/109311bb0361f32d87a2)
* [dbader](https://github.com/dbader/readme-template)
* [zenorocha](https://gist.github.com/zenorocha/4526327)
* [fvcproductions](https://gist.github.com/fvcproductions/1bfc2d4aecb01a834b46)
