# Project Analysis Log: Echoes of Asterion (`GD_prj`)

**Generated Timestamp:** 2026-10-21T15:15:00+05:30  
**Project Name:** Echoes of Asterion (`GD_prj`)  
**Target Engine:** Unity 6.5 (`6000.5.4f1 (d550df8bd089)`)  
**Platform Target:** Low-spec / older laptop hardware (integrated graphics baseline)  
**Git Remote:** `origin` -> `https://github.com/Krrish-Rebba/GD_prj.git` (Tracked branch: `main`)  

---

## 1. Executive Summary & Repository Purpose

`GD_prj` is an active game development repository containing:
1. **Unity 6 Zero-Gravity Horror Prototype:** A single-scene, low-poly procedural prototype where the player navigates the dying research shuttle *Asterion* in zero gravity, avoiding an apex predator ("The Father") and interacting with an inquisitive newborn ("The Child").
2. **Academic Coursework Materials:** ETCS406 Game Development Practical 2 (Paper Prototyping) lab manual, report generator scripts, and Word documentation.
3. **High-Fidelity 3D Assets & Concept Specs:** Production-ready 3D models (`.glb`, `.blend`), reference screenshots, and JSON anatomical/architectural specifications for the player character, alien entities, alien egg/cocoon, and the spacecraft.
4. **Automated Documentation Toolchain:** Python scripts leveraging `python-docx` to generate, style, and update comprehensive academic and game design reports.

---

## 2. Methodology, Resource Conservation & Verification Protocol

In compliance with strict verification and logging standards:
- **Zero Hallucination / Zero Assumption:** Every metric, file format, byte size, and code path in this log has been verified through direct inspection, file reading, and programmatic validation.
- **Resource Conservation:** Unity engine internal cache directories (`Library/`, `Logs/`, `UserSettings/`) contain **24,214 files totaling ~1.89 GB** of auto-generated binaries and hashes. Rather than exhausting context tokens or disk space dumping individual cache hashes, their aggregate file counts and sizes were measured programmatically while preserving their functional categorization.
- **Critical Discovery regarding `designs.docx`:** Programmatic analysis revealed that `designs.docx` is **not** a binary Office Open XML document, but rather a **UTF-8 Markdown text file** (`# Echoes of Asterion — Design Specs`) titled with a `.docx` extension. Treating it as a binary docx causes zip package errors, whereas reading it as Markdown exposes the core design parameters.

---

## 3. High-Level Directory & Storage Breakdown

| Directory / Category | Purpose / Content | File Count | Disk Footprint | Git Status |
| :--- | :--- | :--- | :--- | :--- |
| **Root Files** | Documentation, git configuration, lab reports | 6 files | ~6.43 MB | Tracked & Untracked |
| **`Assets/`** | Unity C# scripts, scenes, instructions, metadata | 14 files (2 subdirs) | ~20.3 KB | Tracked (partial mods) |
| **`Packages/`** | Unity package manifest & dependency lockfile | 2 files | 12.4 KB | Tracked (modified) |
| **`ProjectSettings/`** | Unity engine configuration & project settings | 24 files (1 subdir) | ~60.3 KB | Tracked (partial mods) |
| **`designs/`** | 3D models (`.glb`, `.blend`), concept JSONs, screenshots | 39 files (5 subdirs) | ~84.34 MB | Untracked |
| **`tools/`** | Python document generators & updater scripts | 3 files | 46.9 KB | Tracked / Untracked |
| **`report_render/`** | Intermediate document render directory | 0 files (empty) | 0 B | Git-ignored |
| **`Library/`** | Unity editor artifact database, shader cache, package cache | 24,188 files | 1,891.61 MB | Git-ignored |
| **`Logs/`** | Unity package manager & compiler logs | 16 files | 1.73 MB | Git-ignored |
| **`UserSettings/`** | Unity local editor layouts & preferences | 10 files | 0.05 MB | Git-ignored |

---

## 4. Comprehensive Directory & File Analysis

### 4.1 Root Directory Files

- [`.gitignore`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/.gitignore) (274 bytes)  
  Ignores Unity transient files (`Library/`, `Temp/`, `Logs/`, `Obj/`, `Build/`, `Builds/`, `UserSettings/`, `MemoryCaptures/`), IDE files (`.vs/`, `.vscode/`, `*.csproj`, `*.sln`), and intermediate folder `report_render/`.
- [`README.md`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/README.md) (1,303 bytes)  
  Project overview for *Echoes of Asterion*. Documents Unity version (6000.5.4f1), scene launch instructions, zero-G controls (WASD thrust, Space/Ctrl vertical movement, F flashlight, E interact), game rules, and production next steps.
- [`designs.docx`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/designs.docx) (7,219 bytes)  
  *Format Note:* Plain UTF-8 Markdown text saved with `.docx` extension. Contains locked design specifications:
  - Fixed hull cross-section: 6.1m H × 9.5m W × ≥45m L per compartment (~270m total length).
  - Milestone progression (1: Sample Lab, 2: Medical/Habitation, 3: Engineering Truss, 4: Navigation, 5: Command).
  - Climax ending sequence: Power restoration lights up corridors; adult tracks player; forced child-handover sacrifice; escape via secondary pod.
  - Adult alien ("The Father") anatomical specifications: 2.44m tall, digitigrade quad-arm, EMP capability.
  - Child alien specifications: 0.27m tall, clinging build, soft-glowing eyes, 45s non-lethal radiation pulse.
- [`Practical_2_Paper_Prototype_Lab_Manual.md`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Practical_2_Paper_Prototype_Lab_Manual.md) (19,811 bytes)  
  Coursework manual for B.Tech CSE Semester VII, Course ETCS406 (Game Development). Covers MDA framework, paper prototyping theory, tabletop tokens, rules, playtesting protocols, and pitch rubrics.
- [`Echoes_of_Asterion_Game_Design_Report_Revised.docx`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Echoes_of_Asterion_Game_Design_Report_Revised.docx) (6,354,782 bytes)  
  Comprehensive Word document generated via `tools/create_game_report.py` and updated via `tools/update_report.py`. Contains 10 major chapters covering executive summary, game loop, storyline, milestone tables, technical constraints, light decoys, and EMP mechanics.
- [`Practical_2_Paper_Prototype_Lab_Report.docx`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Practical_2_Paper_Prototype_Lab_Report.docx) (44,345 bytes)  
  Formal lab report for ETCS406 Practical 2 generated via `tools/create_practical_2_report.py`.

---

### 4.2 `Assets/` (Unity Project Source)

- [`Assets/AssistantCustomInstructions.txt`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/AssistantCustomInstructions.txt) (0 bytes)  
  Empty placeholder for Unity AI Assistant prompt configurations.
- [`Assets/Scenes/Main.unity`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/Scenes/Main.unity) (7,079 bytes)  
  The primary Unity scene file. Configured to launch `GameBootstrap.cs` to procedurally spawn the hull, player, and entities.
- **C# Script Files (`Assets/Scripts/`):**
  1. [`AlienAI.cs`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/Scripts/AlienAI.cs) (1,593 bytes, 36 lines)  
     Controls behavior for both alien types via `enum Kind { Baby, Father }`:
     - `Baby`: Orbits the player at radius 2.4m, speed `1.1 + threat * 0.08`. If closer than 1.35m, triggers 45s numbness and displays alert. Non-lethal.
     - `Father`: Patrols when threat level ≥ 3. Detects player only if within `noticeDistance` (7 + threat * 0.65m) **and** player flashlight is active (`PlayerIsLit`). If within 1.45m, triggers immediate elimination and level reload. Deactivates once power is restored.
  2. [`GameBootstrap.cs`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/Scripts/GameBootstrap.cs) (6,495 bytes, 87 lines)  
     Core singleton manager:
     - Sets shadow distance (18m), pixel lights (2), and target frame rate (60 FPS).
     - Procedurally builds the corridor geometry (floor, ceiling, walls, emergency red point lights every 8m).
     - Instantiates zero-G player, spotlight flashlight (range 13m, angle 58°, cyan tint), tasks, and alien entities.
     - Handles raycast interactions (distance 3m on key `E`), flashlight toggle on `F`, HUD display via `OnGUI()`, task progression, and level reload.
  3. [`InteractableTask.cs`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/Scripts/InteractableTask.cs) (472 bytes, 19 lines)  
     Interactable terminal component. Upon activation, turns indicator green (`Color(0.12, 0.85, 0.5)`) and signals `GameBootstrap.CompleteTask()`.
  4. [`LevelDefinition.cs`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/Scripts/LevelDefinition.cs) (2,463 bytes, 40 lines)  
     Data structures for campaign progression. Defines 10 progressive sectors:
     - 01: Sample Lab (threat 1, corridor 34m)
     - 02: Cryo Annex (threat 2, corridor 38m)
     - 03: Medical Bay (threat 3, corridor 42m) — Father introduces here
     - 04: Habitation Ring (threat 4, corridor 46m)
     - 05: Hydroponics (threat 5, corridor 50m)
     - 06: Cargo Truss (threat 6, corridor 54m)
     - 07: Engineering (threat 7, corridor 58m)
     - 08: Navigation (threat 8, corridor 62m)
     - 09: Command Approach (threat 9, corridor 66m)
     - 10: Command Center (threat 10, corridor 72m)
  5. [`PlayerZeroG.cs`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/Scripts/PlayerZeroG.cs) (1,883 bytes, 42 lines)  
     Zero-G physics controller utilizing `CharacterController`:
     - Mouse look with clamped pitch (-80° to +80°).
     - 3-axis thruster translation (WASD horizontal/lateral, Space/LeftCtrl vertical).
     - Inertial momentum: `Vector3.MoveTowards()` acceleration and `Vector3.Lerp()` momentum braking.
     - `Numb(float seconds)` state disables all thruster input while leaving mouse orientation functional.

---

### 4.3 `Packages/` & `ProjectSettings/`

- [`Packages/manifest.json`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Packages/manifest.json) (1,711 bytes)  
  Specifies installed packages: `com.unity.ai.assistant` (2.17.0-pre.1), `com.unity.ai.inference` (2.6.1), `com.unity.multiplayer.center` (1.0.1), and standard modular Unity submodules (physics, audio, animation, ui, etc.).
- [`Packages/packages-lock.json`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Packages/packages-lock.json) (10,692 bytes)  
  Exact lockfile hashes and resolved dependency trees for all package modules.
- [`ProjectSettings/ProjectVersion.txt`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/ProjectSettings/ProjectVersion.txt) (83 bytes)  
  Verifies editor version: `6000.5.4f1` (revision `d550df8bd089`).
- [`ProjectSettings/QualitySettings.asset`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/ProjectSettings/QualitySettings.asset) (9,802 bytes)  
  Configured for low-overhead rendering suitable for older laptops.
- [`ProjectSettings/GraphicsSettings.asset`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/ProjectSettings/GraphicsSettings.asset), [`DynamicsManager.asset`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/ProjectSettings/DynamicsManager.asset), etc.  
  Standard Unity 6 engine project settings assets.

---

### 4.4 `designs/` (3D Models, Schematics & Concept Specs)

The `designs/` folder contains high-fidelity assets totaling **84.34 MB**:

1. **`designs/child/`** (11.66 MB total)
   - `child.glb` (10,176,912 bytes): 3D binary glTF model of the infant alien.
   - `concept.json` (4,441 bytes): Anatomical spec — 1.2m height, digitigrade bipedal, bulbous cranium, quad-arm (2 primary, 2 secondary), pale glowing eyes, `#3A5C5F` base skin.
   - 7× Reference Screenshots (`Screenshot 2026-07-18 202047.png` through `202149.png`).
2. **`designs/egg/`** (14.26 MB total)
   - `egg.glb` (13,128,408 bytes): 3D model of the biomorphic alien cocoon/egg spire.
   - `concept.json` (1,985 bytes): Structural spec — 1.8m height, 1.2m diameter, 3D Voronoi organic lattice, dripping viscous filaments, `#12101A` sludge membrane.
   - 3× Reference Screenshots (`Screenshot 2026-07-18 202421.png` through `202436.png`).
3. **`designs/father/`** (15.89 MB total)
   - `father.glb` (15,068,764 bytes): 3D model of the apex alien patriarch.
   - `concept.json` (4,409 bytes): Anatomical spec — 2.44m height, mesomorphic quad-arm digitigrade, nerve-tendril scalp mane, almond glossy black eyes, 8-pack segmentation.
   - 4× Reference Screenshots (`Screenshot 2026-07-18 201717.png` through `201838.png`).
4. **`designs/human/`** (24.96 MB total)
   - `human.glb` (13,260,188 bytes): 3D model of protagonist Dr. Aris Thorne in tactical space suit.
   - `concept.json` (4,849 bytes): Suit spec — 1.85m height, spherical helmet with full gloss visor, life-support modular backpack, wrist tactical display (cyan emission `#00FFFF`), orange warning node.
   - 5× Orthographic View Renders (`front.png`, `back.png`, `side.png`, `nw.png`, `sw.png` — ~2.3 MB each).
5. **`designs/ship/`** (27.57 MB total)
   - `ship.glb` (12,574,088 bytes): 3D model of the research spacecraft *Asterion*.
   - `Ship.blend` (14,255,169 bytes): Full Blender source scene with hierarchy, materials, and exposed engineering truss.
   - `concept.json` (10,672 bytes): Architectural spec — 270m total length, 6.1m H × 9.5m W fixed interior profile, biomorphic hull plating with blue ion emissive lines.
   - 9× Reference Screenshots (`Screenshot 2026-07-26 192527.png` through `192735.png`).

---

### 4.5 `tools/` (Python Report & Documentation Generator)

- [`tools/create_game_report.py`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/tools/create_game_report.py) (16,115 bytes, 173 lines)  
  Builds `Echoes_of_Asterion_Game_Design_Report_Revised.docx` with custom XML table cell styling, margins, headers, callouts, and milestone matrices.
- [`tools/create_practical_2_report.py`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/tools/create_practical_2_report.py) (24,060 bytes, 410 lines)  
  Generates `Practical_2_Paper_Prototype_Lab_Report.docx` for ETCS406 Game Development coursework.
- [`tools/update_report.py`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/tools/update_report.py) (6,691 bytes, 49 lines)  
  Applies post-design revisions to the Word report, injecting Section 10 rules: Light Decoys, Parent EMP Event, and Child Handover sacrifice.

---

### 4.6 Unity Cache & Transient Directories (Resource-Conserving Assessment)

- **`Library/`** (24,188 files, 1,891.61 MB): Contains compiled assemblies, ShaderCache, ArtifactDB, and PackageCache. Ignored by version control.
- **`Logs/`** (16 files, 1.73 MB): Contains Unity compilation and package manager logs.
- **`UserSettings/`** (10 files, 0.05 MB): Contains local editor window coordinates, inspector layouts, and search filters.
- **`report_render/`** (0 files): Empty intermediate directory.

---

## 5. Git Status & Repository Health Check

1. **Remote Origin:**  
   `https://github.com/Krrish-Rebba/GD_prj.git` (Fetch & Push configured).
2. **Current Branch:**  
   `main` (Up to date with `origin/main`).
3. **Pending Working Tree Modifications:**  
   - Modified tracked files: `Assets/Scenes/Main.unity`, `Echoes_of_Asterion_Game_Design_Report_Revised.docx`, `Packages/manifest.json`, `Packages/packages-lock.json`, `ProjectSettings/EditorBuildSettings.asset`, `ProjectSettings/ProjectSettings.asset`.
   - Untracked files/folders: `designs/` (3D models and concepts), `designs.docx`, `Practical_2_Paper_Prototype_Lab_Manual.md`, `Practical_2_Paper_Prototype_Lab_Report.docx`, `tools/create_practical_2_report.py`.

---

## 6. Actionable Observations & Recommendations

1. **Asset Integration Opportunity:**  
   The prototype currently uses runtime primitives (`GameObject.CreatePrimitive(PrimitiveType.Cube / Sphere / Capsule)` in `GameBootstrap.cs`). High-quality custom 3D models (`ship.glb`, `child.glb`, `father.glb`, `human.glb`, `egg.glb`) exist in `designs/` and can be imported directly into `Assets/` to replace placeholder primitives.
2. **Rename `designs.docx`:**  
   `designs.docx` is formatted as Markdown text. Renaming it to `designs.md` or `DESIGNS_SPEC.md` will eliminate opening errors in Microsoft Word and reflect its true format.
3. **Version Control Staging:**  
   The `designs/` directory contains large binary assets (~84 MB). If committing to GitHub, consider configuring Git LFS for `.glb` and `.blend` files to prevent repository bloat.

---

## 7. Detailed Comparison: Game Design Report vs. Actual Implementation

### 7.1 Quantitative Completion Summary

| Feature / Domain | Report Specification Requirement | Actual Implementation in Codebase | Completion % |
| :--- | :--- | :--- | :--- |
| **Engine & Platform Target** | Unity 6.5 (`6000.5.4f1`), low-spec 2015-era laptop target, 60 FPS, short shadows, low draw calls | Unity 6.5 verified; `GameBootstrap.cs` sets target FPS=60, pixelLightCount=2, shadowDistance=18m | **95%** |
| **Zero-G Movement Mechanics** | 3-axis thrusters, mouse look, momentum braking, low physics overhead | `PlayerZeroG.cs` with WASD + Space/Ctrl, clamped pitch, `MoveTowards` acceleration, `Lerp` brake | **85%** |
| **Flashlight & Light Stealth** | Suit flashlight toggle (`F`); light attracts adult alien; darkness provides refuge | Flashlight spot light toggles via `F`; `AlienAI.cs` checks `PlayerIsLit` to initiate chase | **80%** |
| **Task & Interaction System** | 2 mandatory tasks per sector to unlock bulkhead; raycast interaction (`E`) | `InteractableTask.cs` + raycast interaction on `E` in `GameBootstrap.cs`; turns indicator green | **60%** |
| **Campaign & Sector Progression** | 5 major milestones (Sample Lab -> Command Center), continuous spatial journey | `LevelDefinition.cs` defines 10 progressive sectors with increasing corridor lengths & threats | **50%** |
| **Alien Child AI ("The Child")** | Inquisitive stalker, vent crawling, stealing items, non-lethal 45s numbness pulse, handover choice | Orbits player, triggers 45s numbness pulse on touch (<1.35m); NO stealing, NO vents, NO handover | **40%** |
| **User Interface (HUD)** | 3-recovery indicators, dark minimalistic layout, EMP glitch distortion, task prompts | Legacy `OnGUI` text HUD with title, tasks, prompts, and numbness countdown; NO 3-life icons, NO glitch | **35%** |
| **Alien Adult AI ("The Father")** | Apex predator patrolling from Sector 3, light-tracking, instant death, EMP pulse, decoy reaction | Spawns when threat >= 3; chases lit player; kills on contact (<1.45m); NO EMP, NO decoys, NO patrol nodes | **25%** |
| **3D Art & Environment Asset Pipeline** | Custom biomorphic shuttle interior (~270m), Dr. Thorne suit, Father, Child, Egg/Cocoon models | Models 100% completed in `designs/` (84 MB); **0% integrated** in Unity (uses primitive boxes/spheres) | **25%** (Overall) |
| **Recovery & Checkpoint System** | 3 recovery lives, milestone persistent saves, 4th death resets campaign, escalating alertness | Simple scene reload after 2s; NO 3-life counter, NO cross-milestone persistence, NO alert escalation | **10%** |
| **Narrative Climax & Ending** | Power restored -> primary pod trapped -> child handover distraction -> flee to secondary pod | Setting `PowerRestored=true` and display text on HUD; NO scripted sequences or interactive handover | **10%** |
| **Advanced Stealth (EMP & Decoys)** | Throwable light decoys, flares, parent EMP pulse disabling electrical HUD/doors | Not implemented in code | **0%** |
| **Audio & Sound Design** | Zero-G thruster audio, ambient shuttle hum, vent rustling, EMP static, audio spatialization | Zero audio clips or `AudioSource` components exist in `Assets/` | **0%** |

**Estimated Overall Completion:**
- **Functional Graybox / Playable Mechanics Prototype:** **~35% Complete**
- **Full Production Game (as specified in Design Report):** **~25% – 30% Complete**

---

### 7.2 Detailed Gap Analysis by System

#### 1. Core Mechanics & Controls (Highest Completion: ~80–85%)
- **What is done:** Full zero-G thruster physics in [`PlayerZeroG.cs`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/Scripts/PlayerZeroG.cs), mouse look with pitch clamping (-80° to +80°), flashlight toggling on `F`, raycast terminal interaction on `E`, and temporary 45-second motor numbness.
- **What is missing:** Thruster sound effects, inertia thruster HUD fuel/readout, and movement sound dampening when drifting.

#### 2. Level Design & Environment (Completion: ~35%)
- **What is done:** Procedural generation of a four-walled hallway box (`CreateBox`) with emergency point lights spaced 8 meters apart in [`GameBootstrap.cs`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/Assets/Scripts/GameBootstrap.cs).
- **What is missing:** The true ~270m Asterion deck plan (Sample Lab ~70m, Habitation Spine ~50m, Engineering Truss ~55m, Navigation Chamber ~45m, Command Center ~50m) with fixed 6.1m H × 9.5m W cross-sections, modular bulkhead doors, and environmental props.

#### 3. Alien Behaviors & AI (Completion: ~30%)
- **What is done:**
  - `AlienAI.Kind.Baby` orbits the player and inflicts a 45-second motor freeze when touched.
  - `AlienAI.Kind.Father` spawns at threat ≥ 3, detects lit players within range, and reloads the scene upon contact.
- **What is missing:**
  - *The Father:* Electromagnetic pulse (EMP) event, light decoy distraction reaction, noise detection, patrol waypoints/paths.
  - *The Child:* Vent sounds, item theft, distant visual teasing, and the climactic child-handover sacrifice mechanic.

#### 4. Checkpoint & Life System (Completion: ~10%)
- **What is done:** `GameBootstrap.RestartLevel()` reloads the active scene on death.
- **What is missing:** The 3-life recovery system. The design report requires 3 milestone recoveries before a hard game reset. Currently, dying simply reloads level index 0 without tracking lives or retaining restored subsystem states.

#### 5. Art, Visuals & Audio Pipeline (Completion: ~15%)
- **What is done:** All 3D models ([`ship.glb`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/designs/ship/ship.glb), [`child.glb`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/designs/child/child.glb), [`father.glb`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/designs/father/father.glb), [`human.glb`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/designs/human/human.glb), [`egg.glb`](file:///c:/Users/Krrish%20Rebba/OneDrive/ドキュメント/GD_prj/designs/egg/egg.glb)) and their Blender source files are completely modeled in the `designs/` directory.
- **What is missing:** None of these models are imported into Unity. The game runs entirely on runtime Unity geometric primitives (cubes, spheres, capsules). Sound design is at 0% (no audio clips or audio sources).

---

## 8. Live Development Ledger

**Last updated:** 2026-10-21 (local project session)  
**Tracking rule:** Entries below distinguish implemented source changes from Unity Editor play validation. A feature is only marked play-validated after it has been run in Unity.

### Completed Since Initial Analysis

| Area | Status | Evidence |
| :--- | :--- | :--- |
| Campaign sector progression | Implemented | `CampaignSession` retains the current sector across scene reloads and loads it from `PlayerPrefs` when a new play session starts. |
| Recovery system | Implemented | Three recoveries are tracked and displayed; the fourth death resets the campaign to Sector 1. |
| Father patrol | Implemented | The Father patrols its sector when it cannot see the player and chases a lit player within its notice range. |
| EMP mechanic | Implemented | The Father can disable the suit flashlight for five seconds during a chase. |
| Light decoys | Implemented | `[Q]` places a timed emergency light decoy that the Father investigates. Two decoys are supplied per sector. |
| Narrative ending interaction | Implemented | Completing Sector 10 tasks spawns a secondary escape pod; handing over the Child distracts the Father and permits escape. |
| Procedural audio | Implemented | Runtime-generated hull ambience, thruster feedback, and terminal, decoy, EMP, alarm, and escape cues add no downloaded audio assets. |
| Player-facing documentation | Updated | `README.md` documents decoys, recoveries, EMP, and the finale. |

### Verified Asset Assessment

| Asset | Triangles | Runtime Decision |
| :--- | ---: | :--- |
| `ship.glb` | 284,106 | Optimized copy: 70,010 triangles, 4.54 MB. |
| `father.glb` | 296,321 | Optimized copy: 35,009 triangles, 2.83 MB. |
| `child.glb` | 287,964 | Optimized copy: 35,011 triangles, 2.07 MB. |
| `human.glb` | 290,766 | Optimized copy: 35,011 triangles, 4.42 MB. |
| `egg.glb` | 283,165 | Optimized copy: 35,011 triangles, 3.33 MB. |

### Pending Work, Ordered by Dependency

1. **Unity compile and play validation:** Open `Assets/Scenes/Main.unity`, resolve any compiler errors, and exercise the ten-sector loop, recoveries, EMP, decoys, and finale.
2. **Asset admission:** Optimized GLBs are present in `Assets/Art/Optimized/`; complete Unity package resolution, material setup, scale, colliders, LOD setup, and prefab placement.
3. **Environment replacement:** Replace the procedural hallway primitives with modular Asterion rooms, bulkheads, props, and encounter spaces.
4. **UI upgrade:** Replace the debug-style `OnGUI` HUD with a production UI showing objectives, recoveries, decoys, flashlight status, EMP interference, and finale prompts.
5. **Audio polish:** Replace or layer the current procedural cues with authored Child, Father, environmental, and spatialized sound assets.
6. **AI polish:** Add patrol waypoints, sound/noise investigation, line-of-sight occlusion, Child teasing/vent behavior, and encounter balancing.
7. **Save-game polish:** Add a clear "new campaign" action and persistence for completed objectives where appropriate.
8. **Performance pass:** Profile target hardware after optimized assets and environment geometry exist; set texture, LOD, lighting, occlusion, and draw-call budgets from measured data.

### Visual Performance Direction

- Target a stylized low-poly horror presentation, using silhouettes, local lights, fog, and emissive accents as the primary visual language.
- Retain the existing low-spec settings: 60 FPS target, 18 m shadow distance, two pixel lights, and no dependency on realtime global illumination.
- Exclude expensive post-processing chains, high-density particles, high-poly runtime models, and mandatory realtime reflections.

### Current Completion Estimate

- **Playable graybox prototype:** ~50% (up from ~35%).
- **Full production game against the design report:** ~35% (up from ~25–30%).

### Known Blockers

- The `game-dev` asset workflow CLI is not installed on this machine.
- `glTFast` has been added to the Unity package manifest. Unity must resolve the package when the project is next opened before direct `.glb` import can be validated.
- No Unity Editor play validation has been performed for the new source changes yet.

