<div align="center">

# MiniOS - Educational Operating System Simulator

**Understand Operating System Concepts Through Practical Simulation**

</div>

MiniOS is a Python-based educational operating system simulator designed to help students understand the fundamental concepts, responsibilities, and working principles of an Operating System (OS).

It demonstrates how an operating system manages processes, memory, files, disk space, users, permissions, CPU scheduling, and system resources through an interactive command-line interface and a web-based explorer.

> **Note:** MiniOS is an educational simulator, not a real or bootable operating system. It runs as a Python application on an existing operating system such as Windows, Linux, or macOS.

<div align="center">

##  📖 Table of Contents
</div>

- [What is an Operating System?](#what-is-an-operating-system)
- [Purpose of an Operating System](#purpose-of-an-operating-system)
- [How Does an Operating System Work?](#how-does-an-operating-system-work)
- [What is MiniOS?](#what-is-minios)
- [How MiniOS Works](#how-minios-works)
- [Features](#features)
- [Operating System Concepts Demonstrated](#operating-system-concepts-demonstrated)
- [Commands](#commands)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Installation and Execution](#installation-and-execution)
- [Data Persistence](#data-persistence)
- [Limitations](#limitations)
- [Learning Objectives](#learning-objectives)
- [Future Improvements](#future-improvements)
- [Author](#author)

<div align="center">

## What is an Operating System?

</div>

<<<<<<< HEAD
An Operating System (OS) is system software that acts as an interface between the user and computer hardware. It manages hardware and software resources and provides an environment in which application programs can run.
=======
The main purpose of an operating system is to make a computer easier and safer to use while managing its hardware and software resources efficiently.
>>>>>>> d2f18138f18547d2338bb2e399729a24490a19d4

**Examples of Operating Systems:**
- Windows
- Linux
- macOS
- Android
- iOS

**Main Responsibilities of an OS:**

- **Process Management:** Manages running programs and their execution.
- **Memory Management:** Allocates and releases memory for processes.
- **File Management:** Organizes files and controls file access.
- **CPU Scheduling:** Determines which process gets CPU time.
- **Device Management:** Coordinates access to hardware devices.
- **Storage Management:** Tracks and manages storage space.
- **Security and Protection:** Controls access to system resources.

<div align="center">

## Purpose of an Operating System

</div>

The main purpose of an operating system is to make a computer easier, safer, and more efficient to use by managing its hardware and software resources.

An operating system acts as a bridge between users, applications, and computer hardware.

**An Operating System helps to:**

- Provide an interface between the user and the computer.
- Execute and manage application programs.
- Allocate CPU time and memory to processes.
- Organize files and manage storage.
- Control access to system resources.
- Coordinate input and output operations.
- Detect and handle system errors.
- Improve the efficient use of available resources.

> Without an operating system, applications would need to manage many low-level hardware operations themselves.

<div align="center">

## How Does an Operating System Work?

</div>
<<<<<<< HEAD

An operating system manages communication between users, applications, and computer hardware.

A simplified view of how a computer system operates:
=======
A simplified view how a computer system operates.
>>>>>>> d2f18138f18547d2338bb2e399729a24490a19d4

```text
+------------------------------------------+
|                  User                    |
+------------------------------------------+
                    |
                    v
+------------------------------------------+
|          Applications / Commands         |
+------------------------------------------+
                    |
                    v
+------------------------------------------+
|             Operating System             |
|                                          |
|  +------------------------------------+  |
|  |        Process Management          |  |
|  +------------------------------------+  |
|  |         Memory Management          |  |
|  +------------------------------------+  |
|  |          File Management           |  |
|  +------------------------------------+  |
|  |           CPU Scheduling           |  |
|  +------------------------------------+  |
|  |           Disk Management          |  |
|  +------------------------------------+  |
|  |           User Management          |  |
|  +------------------------------------+  |
|  |          System Monitoring          |  |
|  +------------------------------------+  |
+------------------------------------------+
                    |
                    v
+------------------------------------------+
|                 Hardware                 |
|                                          |
|           CPU | RAM | Disk | Devices     |
+------------------------------------------+
```

<div align="center">

## What is MiniOS?

</div>

MiniOS is a Python-based educational operating system simulator that demonstrates selected operating system concepts through practical implementation.

It provides two interfaces:

- **Command-Line Interface (CLI):** Allows users to execute commands and explore different OS operations.
- **Web-Based Explorer:** Provides a browser-based interface to explore project files, understand how MiniOS works, and interact with the simulator through a web terminal.

MiniOS simulates several operating system functionalities, including:

- Process management
- Memory management
- File management
- CPU scheduling
- Disk and storage management
- User management and file permissions
- System monitoring

The project is designed for students and beginners who want to understand operating system concepts through hands-on experimentation.

> MiniOS is intended for educational purposes and does not directly control physical hardware or replace a real operating system.

<div align="center">

## How MiniOS Works

</div>

MiniOS provides two ways to interact with the simulator: the command-line interface and the web-based explorer.

<<<<<<< HEAD
### 1. Command-Line Interface

The CLI starts through the `main.py` entry point. It displays a welcome message and accepts commands through an interactive shell.

**Command Execution Flow:**

1. **Start:** Run `main.py` using Python.
2. **Input:** Enter a command at the `MiniOS>` prompt.
3. **Processing:** MiniOS identifies the command and its arguments.
4. **Module Execution:** The relevant Python module performs the requested operation.
5. **Output:** MiniOS displays the result, status, or error message.
6. **Repeat:** The shell waits for the next command.

### 2. Web-Based Explorer

The web interface starts through `app.py`, which uses Flask to provide browser-based access to MiniOS.

**Web Execution Flow:**

1. **Start:** Run `app.py` to launch the Flask development server.
2. **Open:** Access the local web application in a browser.
3. **Explore:** Navigate through the Overview, Explore Files, and How It Works sections.
4. **Terminal Input:** Enter supported commands in the web terminal.
5. **Processing:** The Flask application communicates with the MiniOS command-handling functionality.
6. **Output:** The browser displays the command result.

Both interfaces allow users to explore the simulator, while the web explorer also provides a visual way to understand the project.
=======
- Its purpose is to simulate selected operating system concepts so user can explore how resource management
and common system operations work.

- MiniOS provides commands for managing virtual processes, memory allocations, file-permissions, disk allocations, and system monitoring.

- It is intended for learning, experimentation and understanding basic OS concepts-not for replacing a real operating system.
>>>>>>> d2f18138f18547d2338bb2e399729a24490a19d4

<div align="center">

## Features

</div>

<<<<<<< HEAD
### 1. File Management
- Create, read, write, and delete files.
- Manage file access through basic permissions.
=======
- MiniOS starts through its Python entry point main.py, which displays a welcome message and accepts command through an interactive command-line shell.
>>>>>>> d2f18138f18547d2338bb2e399729a24490a19d4

### 2. Process Management
- Start and manage simulated processes.
- Assign process IDs, names, burst times, and priorities.
- List and stop processes.

### 3. Memory Management
- Allocate memory to processes.
- Track memory usage and available memory.
- Release allocated memory.

### 4. CPU Scheduling

Demonstrates three CPU scheduling algorithms:

- First Come, First Served (FCFS)
- Round Robin (RR)
- Priority Scheduling

Displays waiting time, turnaround time, and average scheduling results.

### 5. User Management
- Create user accounts.
- List registered users.
- Check login credentials.

### 6. File Permissions
- Demonstrates basic access control.
- Controls file reading, writing, and deletion permissions.

### 7. Disk and Storage Management
- Simulate disk-space allocation.
- Release allocated disk space.
- Display total, used, and free storage.

### 8. System Monitoring
- Monitor simulated processes.
- View memory and disk usage.
- Display system statistics through a monitoring dashboard.

### 9. System Utilities
- Display current user and working directory.
- List files and display the current date.
- View system information.
- Clear the terminal and log out.

### 10. Data Persistence
- Store selected application data using JSON files.
- Retain user information, file permissions, and disk allocation records between executions.

<div align="center">

## Operating System Concepts Demonstrated

</div>

MiniOS demonstrates the following fundamental operating system concepts through practical simulation:

| OS Concept | MiniOS Demonstration |
|---|---|
| Process Management | Starting, listing, and stopping simulated processes |
| CPU Scheduling | FCFS, Round Robin, and Priority Scheduling |
| Memory Management | Allocating and releasing memory |
| File Management | Creating, reading, writing, and deleting files |
| Protection | Basic user-based file permissions |
| User Management | User creation and login checks |
| Storage Management | Simulated disk allocation and release |
| Resource Monitoring | Process, memory, and disk statistics |
| Data Persistence | JSON-based application data storage |
| Command Interface | Interactive command-line shell |

## Commands

MiniOS provides commands for managing simulated operating system resources. Enter `help` inside the CLI to view all available commands.

### 1. Basic System Commands

```text
help
info
clear
echo <message>
exit
```

### 2. File Management

```text
create <filename>
write <filename> <content>
read <filename>
delete <filename>
```

### 3. Process Management

```text
start <process> <burst_time> <priority>
processes
stop <pid>
```

### 4. Memory Management

```text
memory
allocate <process> <size>
free <process>
```

### 5. CPU Scheduling

```text
schedule
rr <time_quantum>
priority
```

### 6. User Management

```text
create_user <username> <password> [role]
users
login <username> <password>
logout
role <username>
whoami
```

### 7. Disk Management

```text
disk
diskinfo
allocate_disk <filename> <size>
free_disk <filename>
```

### 8. System Monitoring

```text
system_status
process_monitor
memory_monitor
disk_monitor
system_statistics
dashboard
```

### 9. System Utilities

```text
pwd
ls
date
systeminfo
```

<div align="center">

## 📂 Project Structure
</div>

```
MiniOS/
│
├── MiniOS-Explorer/
│   ├── index.html
│   ├── script.js
│   └── style.css
│
├── packages/
│   └── .gitkeep
│
├── app.py
├── main.py
├── cpu_schedulor.py
├── disk_manager.py
├── file_manager.py
├── memory_manager.py
├── process_manager.py
├── system_monitor.py
├── user_manager.py
│
├── disk_storage.json
├── file_permissions.json
├── users.json
│
├── alice.txt
├── aman.txt
├── guest.txt
├── rahul.txt
│
├── Makefile
├── .gitignore
├── README.md
└── STRUCTURE.md
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Main entry point, command loop, and command routing |
| `file_manager.py` | File operations and file permissions |
| `process_manager.py` | Simulated process management |
| `memory_manager.py` | Memory allocation and usage tracking |
| `cpu_schedulor.py` | CPU scheduling algorithms |
| `user_manager.py` | User creation, login checks, and roles |
| `disk_manager.py` | Disk-space allocation and tracking |
| `system_monitor.py` | System status, resource monitoring, and statistics |
| `.gitignore` | Excludes selected local and generated files |
| `README.md` | Project documentation |

## Technologies Used

MiniOS is developed using the following technologies:

| Technology | Purpose |
|---|---|
| Python | Core application logic and operating system simulation |
| Flask | Backend framework for the web-based explorer |
| HTML5 | Structure of the web interface |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interaction and API communication |
| JSON | Storing application data and configurations |
| Git | Version control |
| GitHub | Source code hosting and project management |

## Installation and Execution

Follow these steps to run MiniOS on your computer.

### Prerequisites

Make sure the following software is installed:

- Python 3.10 or above
- Git
- A code editor such as Visual Studio Code

### 1. Clone the Repository

```bash
git clone https://github.com/vaibhsh17/MiniOS.git
```

### 2. Open the Project Directory

```bash
cd MiniOS
```

### 3. Install Dependencies

Install Flask using pip:

```bash
python -m pip install flask
```

### 4. Run the Command-Line Interface

Start MiniOS using:

```bash
python main.py
```

The MiniOS command-line interface will start in your terminal.

### 5. Run the Web Explorer

Open another terminal in the project directory and execute:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

The MiniOS Web Explorer will open in your browser.

> **Note:** Keep the Flask terminal running while using the Web Explorer. Press `Ctrl + C` in the terminal to stop the Flask server.

## Data Persistence

MiniOS uses JSON files to store selected application data so that certain information remains available between program runs.

The following files are used for data persistence:

| File | Stored Information |
|---|---|
| `users.json` | User account data |
| `file_permissions.json` | File permission records |
| `disk_storage.json` | Simulated disk allocation records |

These JSON files are maintained locally by the application.

> **Note:** Data persistence applies to selected information. Not every part of the simulated system state is necessarily saved between runs.

## Limitations

MiniOS is an educational operating system simulator. It demonstrates selected operating system concepts through a Python application.

Its current limitations include:

- MiniOS is not a real or bootable operating system.
- It does not directly manage physical hardware or devices.
- Process scheduling is simulated rather than performed by an actual CPU scheduler.
- Memory and disk management use simulated resources.
- It does not provide real operating system-level process isolation.
- Some system information is maintained only during program execution.
- It is designed for learning and experimentation rather than production use.

## Learning Objectives

MiniOS helps learners understand fundamental operating system concepts through practical simulation.

By exploring this project, learners can:

- Understand the responsibilities and basic working of an operating system.
- Learn how processes are created, managed, and monitored.
- Understand CPU scheduling algorithms such as FCFS, Round Robin, and Priority Scheduling.
- Explore basic memory allocation and management.
- Understand file operations and permission management.
- Learn how simulated disk space is allocated and released.
- Understand basic user management and authentication concepts.
- Learn how system resources can be monitored.
- Understand how JSON files can be used for data persistence.
- Practice Python programming and modular project development.
- Explore communication between a Flask backend and a web frontend.

## Future Improvements

MiniOS can be extended further to demonstrate additional operating system concepts and improve its functionality.

Possible future improvements include:

- Adding more CPU scheduling algorithms.
- Improving memory management simulation.
- Introducing process synchronization concepts.
- Demonstrating deadlock handling and prevention.
- Improving file system organization.
- Enhancing user roles and permission management.
- Adding more detailed system monitoring features.
- Improving the web interface with additional interactive visualizations.
- Adding more test cases for different system operations.

<div align="center">

## 👨‍💻 Author
</div>

- GitHub: [vaibhsh17](https://github.com/vaibhsh17)

<<<<<<< HEAD
MiniOS is an educational project developed to explore and demonstrate fundamental operating system concepts through Python and web technologies.
=======
> These files are generated locally as the application runs and are excluded from version control through `.gitignore`.

<div align="center">

## 🎓 Learning Objectives
</div>

- Understanding the responisibilities of an operating system.
- Organizing a Python project into seperate modules.
- Working with functions, dictionaries, lists and file operations.
- Implementing command parsing and input validation.
- Simulating process, memory and disk resource management.
- Understanding basic scheduling algorithms.
- Persisting application data using JSON.

<div align="center">

## 💬 Purpose to make this project
</div>

<div align="center">

## 👨‍💻 Owner
</div>

- This project is created and maintained by **[Vaibhav](https://github.com/vaibhsh17)**.
>>>>>>> d2f18138f18547d2338bb2e399729a24490a19d4
