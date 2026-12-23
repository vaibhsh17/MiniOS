## 🌳 MiniOS - Project Structure

This document outlines the high-level structure of RepX. The project follows a layered architecture separating engine logic, application behavior, and reusable modules.

```
|   .gitignore
|   CHANGELOG.md
|   CONTRIBUTING.md
|   LICENSE
|   Makefile
|   README.md
|   STRUCTURE.md
|   
+---docs
|   |   dev-logs.md
|   |   
|   +---flowcharts
|   |       App_Engine_v1.png
|   |       App_Layout_v1.png
|   |       App_Renderer_Pipeline.png
|   |       
|   +---releases
|   |       INDEX.md
|   |       v0.1.0.md
|   |       v0.2.0.md
|   |       
|   \---workflow
|           page-systems.md
|           section-dividers.md
|           
+---packages
|   |   .gitkeep
|   |   
|   \---pdcurses
|       +---include
|       |       curses.h
|       |       panel.h
|       |       
|       \---lib
|               pdcurses.a
|               
+---prototype
|       canonicalStrings.jsonc
|       L_entrySchema.jsonc
|       L_stateSchema.jsonc
|       S_entrySchema.jsonc
|       S_stateSchema.jsonc
|       
+---snippets
|       pgTemp.code-snippets
|       secDiv.code-snippets
|       
\---src
    +---engine
    |   |   .gitignore
    |           
    +---interfaces
    |   +---cli
    |   |       .gitignore
    |   |       
    |   +---gui
    |   |       .gitignore
    |   |       
    |   \---tui
    |       |   main.cpp
    |       |   
    |       +---app
    |       |       layout.cpp
    |       |       layout.hpp
    |       |       navigation.cpp
    |       |       navigation.hpp
    |       |       renderer.cpp
    |       |       renderer.hpp
    |       |       state.cpp
    |       |       state.hpp
    |       |       
    |       +---core
    |       |   |   engine.cpp
    |       |   |   engine.hpp
    |       |   |   options.hpp
    |       |   |   registry.cpp
    |       |   |   registry.hpp
    |       |   |   
    |       |   \---reputation
    |       |           repEngine.hpp
    |       |           rep_inputOutput.cpp
    |       |           
    |       +---modules
    |       |       settings.cpp
    |       |       settings.hpp
    |       |       utils.cpp
    |       |       utils.hpp
    |       |       
    |       \---pages
    |               EXIT.cpp
    |               HOME.cpp
    |               NEW.cpp
    |               OPEN.cpp
    |               SETTINGS.cpp
    |               
    \---modes
        +---ledger
        |       .gitignore
        |       
        \---standard
                .gitignore
```

## 🔍 Overview

### /MiniOS-Explorer
Contains the frontend implementation of MiniOS, providing an interactive web-based interface for interacting with the simulator.

index.html – Defines the structure of the web interface.
style.css – Handles interface styling and visual presentation.
script.js – Manages frontend interactions and communication with the backend.
package.json – Maintains frontend package configuration and npm dependencies.

### /app.py

Acts as the application backend and integration layer.
Initializes the Flask application.
Serves the MiniOS Explorer interface.
Handles API requests from the frontend.
Connects user commands with the appropriate backend modules.

### /main.py

Provides the command-line entry point for MiniOS.
Handles terminal-based user interaction.
Processes commands and invokes relevant system modules.

## ⚙️ Core System Modules

### /process_manager.py
Responsible for process management.
Process creation and PID assignment.
Process listing and status tracking.
Process termination.

### /memory_manager.py
Handles simulated memory management.
Tracks total, used, and available memory.
Supports memory allocation and deallocation.
Maintains allocated memory records.

### /cpu_schedulor.py
Implements CPU scheduling functionality.
First Come First Served (FCFS).
Round Robin (RR).
Priority Scheduling.
Gantt Chart generation.
Scheduling algorithm comparison.

### /disk_manager.py
Responsible for simulated disk management.
Disk usage monitoring.
Disk space allocation and deallocation.
Available disk space tracking.

### /file_manager.py
Handles basic file system operations.
File creation and deletion.
Reading and writing file contents.

### /system_monitor.py
Responsible for system monitoring functionality.

### /user_manager.py
Responsible for user management functionality.

## 🏗️ Architecture Overview

MiniOS follows a modular architecture with three major layers:

Interface Layer – Provides command-line and web-based user interaction.
Application Layer – Handles command processing, API communication, and integration.
System Simulation Layer – Implements process, memory, CPU scheduling, disk, and file management.

```
                 USER
                   |
          +--------+--------+
          |                 |
      CLI Interface    Web Interface
       (main.py)     (MiniOS Explorer)
                           |
                      Flask API
                       (app.py)
                           |
                 Command Processing
                           |
          +----------------+----------------+
          |        |       |       |        |
        Process  Memory   CPU     Disk     File
        Manager  Manager Scheduler Manager Manager
          |        |       |       |        |
          +--------+-------+-------+--------+
                           |
                    MiniOS Simulator
```
