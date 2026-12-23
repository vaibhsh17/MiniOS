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

/MiniOS-Explorer

Contains the frontend implementation of MiniOS, providing an interactive web-based interface for interacting with the simulator.

index.html – Defines the structure of the web interface.

style.css – Handles interface styling and visual presentation.

script.js – Manages frontend interactions and communication with the backend.

package.json – Maintains frontend package configuration and npm dependencies.

/app.py

Acts as the application backend and integration layer.

Initializes the Flask application.

Serves the MiniOS Explorer interface.

Handles API requests from the frontend.

Connects user commands with the appropriate backend modules.

/main.py

Provides the command-line entry point for MiniOS.

Handles terminal-based user interaction.

Processes commands and invokes relevant system modules.
