# File Integrity Monitor

A Python desktop application that detects changes to files by comparing their SHA-256 hashes against previously saved directory baselines. The project demonstrates a practical defensive cybersecurity concept through file hashing, persistent storage, and a graphical user interface.

## Features

- Register directories and create baseline snapshots.
- Calculate individual file hashes using SHA-256.
- Detect added, modified, and deleted files during validation.
- Store directory information, file hashes, and snapshot timestamps in JSON files.
- Update or remove existing baselines through a Tkinter interface.

## Getting Started

### Requirements

- Python 3 with Tkinter available.
- No third-party Python packages are required by the current source code.

### Run the application

```bash
git clone https://github.com/jmchi0707-cmd/JoseChi-FileIntegrityMonitor.git
cd JoseChi-FileIntegrityMonitor
python graphics.py
```

On Windows, `py graphics.py` is another option if the `python` command is unavailable. Run the command from the repository's root directory.

## Usage

1. Click **Add** and select a directory to create its initial baseline.
2. Select the saved directory and click **Validate** to compare its current files against the baseline.
3. Review the reported file changes in the information panel.
4. Click **Snap** to replace the baseline after reviewing and accepting any changes.
5. Click **Remove** to delete a saved baseline from the application.

For a quick demonstration, create a disposable test directory, add a few text files, and register it. Edit one file, add another, and delete a third. Select the directory and click **Validate** to see the changes.

## How It Works

1. The backend reads each file directly inside the selected directory and calculates its SHA-256 hash in chunks.
2. The file names and hashes are saved in a timestamped JSON snapshot. A separate registry tracks saved directories and their associated snapshots.
3. During validation, the application calculates the current hashes and compares them with the saved baseline to identify differences.
4. The graphical interface displays the comparison results and provides controls for managing baselines.

## Project Structure

```text
Logic.py       # Hashing, validation, and baseline management
graphics.py    # Tkinter application and backend integration
components/    # Reusable GUI components
themes/        # Interface styling and theme configuration
```

The application creates `registry.json` and the `snapshots/` directory at runtime. These files contain local monitoring information and should not be committed to GitHub.

## Technologies

- Python
- Tkinter
- SHA-256 (`hashlib`)
- JSON
- File-system operations (`pathlib`)

## Contributions

- **Jose Chi:** Developed the monitoring backend, including SHA-256 hashing, path validation, JSON persistence, baseline management, and file-change comparison.
- **Ilan Ascencio:** Developed the graphical interface and reusable GUI components.

The backend and interface were integrated to create a collaborative desktop application.

## Scope and Limitations

This is an educational file integrity monitoring project. Validation is performed on demand rather than continuously. The current implementation scans files directly inside selected directories, not nested subdirectories. It identifies differences from a saved baseline but does not determine whether a change is malicious. For reliable integrity verification, the baseline itself must be protected from unauthorized modification.
