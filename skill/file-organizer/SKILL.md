---
name: file-organizer
description: Organizes files into folders based on their file extensions and generates a summary of the changes.
---

# File Organizer Skill

## Instructions

1. Inspect all files in the specified directory.
2. Identify each file's extension.
3. Create destination folders based on file types:
   - PDFs
   - TextFiles
   - Images
   - CSVFiles
   - OtherFiles
4. Move files into their appropriate folders.
5. Never overwrite or delete existing files. If a destination filename already exists, leave the original in place and report the conflict.
6. Generate a summary.txt describing the files organized and their destination folders.
7. Verify that all files were moved successfully and report any problems.

These instructions should work with any specified directory, not just one particular project.
