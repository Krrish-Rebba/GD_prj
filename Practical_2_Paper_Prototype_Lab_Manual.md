# LAB MANUAL EXPERIMENT / PRACTICAL RECORD

**Course Code:** ETCS406  
**Course Title:** Game Development  
**Program:** B. Tech Computer Science and Engineering  
**Semester:** VII  
**Lab Hours:** 4 Hours  
**Credits:** 01  
**Practical No.:** 02  
**Title of Experiment:** Paper Prototype of an Original Game Idea  

---

## 1. OBJECTIVE
To conceptualize, design, and validate a physical paper prototype of an original game idea (*Echoes of Asterion*), incorporating defined mechanics, dynamics, aesthetics (MDA framework), characters, environmental rules, and win/loss conditions. Furthermore, to structure and deliver a professional 3–5 minute pitch presentation simulating industry-standard game ideation, playtesting, and design communication.

---

## 2. PRE-REQUISITES & THEORETICAL BACKGROUND

### 2.1 Game Design & The MDA Framework
Game design formalizes interactive experiences through the **MDA Framework** (Hunicke, LeBlanc, Zubek):
1. **Mechanics (Rules & Systems):** The formal rules, components, data structures, and algorithms defining the game world (e.g., movement grid, flashlight toggle, enemy patrol heuristics, stamina tokens).
2. **Dynamics (Run-time Behavior):** The emergent gameplay behavior that occurs when the player interacts with the mechanics (e.g., risk-reward assessment of turning on the flashlight, stealth hiding, resource scarcity tension).
3. **Aesthetics (Emotional Responses):** The desirable emotional responses evoked in the player (e.g., Sensation, Narrative, Challenge, Suspense/Fear, Discovery).

### 2.2 Role of Paper Prototyping in Game Engineering
Paper prototyping is a rapid, low-cost methodology used to:
- Test core game loops and rule interactions before writing a single line of code.
- Uncover balance issues, exploit loops, and degenerate strategies at zero development cost.
- Test user experience (UX) and feedback loops physically on a tabletop layout.
- Facilitate iterative game balancing through physical tokens, cards, and dice/movement grids.

---

## 3. MATERIALS REQUIRED
- Heavy cardstock / A4 chart paper (for sector board tiles and UI dashboards)
- Colored markers, fine-liners, and highlighters (for color-coding zones, light cones, and consoles)
- Index cards / sticky notes (for event decks, console hacking minigames, and state cards)
- Custom card tokens / Standees:
  - 1× Player Standee (Engineer *Dr. Aris Thorne*)
  - 1× Apex Alien Standee (*The Sire / Father*)
  - 1× Lurker Alien Standee (*The Infant / Child*)
  - 4× Objective Console Markers (Blue tokens)
  - 10× Battery / Oxygen resource tokens
  - 1× Flashlight Directional Cone (Transparent triangular cutout)
- Six-sided die ($1\text{d}6$) for unpredictable zero-G alien drifting and event resolution.

---

## 4. LAB TASKS & IMPLEMENTATION

```
========================================================================================
TASK 1: IDEATION AND CONCEPT DEVELOPMENT
========================================================================================
```

### 4.1 Game Concept Overview
- **Game Title:** *Echoes of Asterion: Zero-G Extraction*
- **Genre:** First-Person Sci-Fi Stealth Survival Horror / Puzzle Navigation
- **Theme:** Hard science-fiction, derelict space vessel, zero-gravity isolation, claustrophobic body horror.
- **Target Audience:** Core gamers aged 16–35 who enjoy tactical horror, deliberate resource management, and atmospheric tension (similar to *Alien: Isolation*, *Dead Space*, and *Signalis*).
- **Target Platform:** PC / Consoles.

### 4.2 Narrative Premise & World-Building
In the deep expanse of the Asterion Belt, research vessel *BHARAT-Asterion-IV* went silent following an uncontained biological extraction from a deep-space comet core. You play as **K. Rebba**, the lone surviving systems engineer. Trapped in a zero-gravity environment with failing backup generators, you must traverse 10 dangerous shuttle sectors—from the Sample Laboratory up to the Command Deck—to activate the emergency escape pod. Two distinct life forms stalk the corridors: a hyper-fast juvenile creature that paralyzes its prey, and a towering, blind apex predator that hunts exclusively by light detection and thruster vibrations.

### 4.3 Core Objective & Progression
- **Primary Objective:** Advance through Sector 01 to Sector 10, reach the Command Bridge, and initiate the Escape Pod sequence.
- **Sector Objective:** In each sector, locate, navigate to, and interact with **Two Primary Blue Objective Consoles** to reroute auxiliary power and unlock the sector's hydraulic blast doors.
- **Win Condition:** Clear all 10 sectors, activate the final escape sequence, and eject before vessel life support reaches 0%.
- **Loss Condition:** 
  1. Being intercepted by *The Sire* (Fatal strike / instant sector failure).
  2. Complete depletion of the suit's emergency oxygen/power reserves.

### 4.4 Formal Mechanics, Rules & Enemy AI Specifications

| Component / System | Rules & Mechanics Specification | In-Game Dynamic & Psychological Effect |
| :--- | :--- | :--- |
| **Zero-G Inertia Movement** | Movement uses micro-thrusters with vector momentum. Deceleration takes 1 turn/tick unless braking against a bulkhead. | Creates disorientation, deliberate navigation, and limits erratic escape sprinting. |
| **Tactical Flashlight** | Toggled ON/OFF. When ON: Illuminates a 3-tile forward cone, reveals blue terminals & hidden hazards. However, increases visibility to predators. | **Core Risk-Reward Mechanic**: You cannot solve objectives in the dark, but turning on the light exposes you to immediate death. |
| **Enemy 1: The Child (Infant Lurker)** | Blind to light; tracks sound/vibrations. Fast-moving. If it collides with the player, it latches onto the helmet, causing **Neural Numbness** (Stuns player for 45s / 2 turns), then retreats into vents. Non-lethal on its own. | Induces vulnerability and panic; leaves the player motionless in pitch darkness while the lethal predator is nearby. |
| **Enemy 2: The Father (The Sire / Stalker)** | Patrols sectors 3–10. **Completely blind in total darkness**, but instantly alerts to any light beam in its line of sight or heavy thruster bursts. Lethal on physical contact. | Forces pure stealth, strict flashlight discipline, and spatial memory memorization. |
| **Blue Objective Consoles** | 2 required per sector. Hacking requires 1 uninterrupted interaction turn while within 1 adjacent tile. | Forces player to remain stationary at fixed points of interest. |

### 4.5 Characters, Environment & Game Flow

```mermaid
graph TD
    A[Player Enters Sector] --> B[Assess Dark Environment]
    B --> C{Flashlight Decision}
    C -- Toggle ON --> D[Illuminate 3-Tile Cone]
    D --> E[Locate Blue Consoles]
    D --> F[Alerts The Sire if in Line of Sight]
    C -- Keep OFF --> G[Navigate in Pitch Darkness]
    G --> H[Risk Running into Infant / Hazards]
    E --> I[Interact & Hack Console 1 of 2]
    I --> J[Interact & Hack Console 2 of 2]
    J --> K[Blast Door Unlocks]
    K --> L[Proceed to Next Sector]
    F --> M[Sire Initiates Hunt Mode]
    M --> N{Player Breaks Line of Sight & Kills Lights?}
    N -- Yes --> O[Sire Returns to Patrol]
    N -- No --> P[Caught: Lethal Demise & Sector Restart]
```

---

```
========================================================================================
TASK 2: PAPER PROTOTYPE CREATION & DESIGN
========================================================================================
```

### 4.6 Paper Prototype Architecture & Layout
To simulate the real-time 3D Unity experience on paper, the game was converted into a turn-based grid simulation using modular cards, tokens, and visual overlay sheets.

#### A. Modular Sector Board (Paper Grid)
- **Grid Layout:** $6 \times 6$ square grid representing a single shuttle sector (e.g., Sample Lab, Hydroponics, Reactor Core, Command Bridge).
- **Tile Types:**
  - `[ . ]` Clear Zero-G Corridor (1 Action Point to drift)
  - `[ # ]` Solid Bulkhead / Wall (Blocks line of sight and movement)
  - `[ C ]` Blue Objective Console Node (Interactable)
  - `[ V ]` Maintenance Vent Shaft (Infant spawn/transit point)
  - `[ D ]` Heavy Blast Door (Locked until both consoles are hacked)
  - `[ X ]` Debris / Hazard Obstacle (Requires manual push or detour)

#### B. Paper Prototype Component Diagram

```
+---------------------------------------------------------------+
|                      SECTOR 03: HYDROPONICS                   |
|  [ D-Exit ]  [ . ]      [ . ]      [ . ]      [ V-Vent ] [ . ]|
|  [ . ]       [ # Wall ] [ # Wall ] [ . ]      [ . ]      [ . ]|
|  [ . ]       [ C-Console1] [ . ]   [ . ]      [ # Wall ] [ . ]|
|  [ . ]       [ . ]      [ . ]      [ . ]      [ C-Console2] [ . ]|
|  [ . ]       [ # Wall ] [ . ]      [ # Wall ] [ . ]      [ . ]|
|  [ P-Start ] [ . ]      [ . ]      [ . ]      [ . ]      [ . ]|
+---------------------------------------------------------------+
|  FLASH-CONE: [>>>] (Transparent triangle placed on Player tile)|
+---------------------------------------------------------------+
```

#### C. Paper UI & Player Dashboard
A dedicated paper sheet tracking player vitals and suit status:
1. **Flashlight Toggle Dial:** Dual-sided token (`[LIGHT ON]` / `[LIGHT OFF]`).
2. **Suit Battery / Oxygen Tracker:** 10-step progress track (Ticks down when thrusters/lights are active).
3. **Neural Status Card:** `[NORMAL]` / `[NUMBED / PARALYZED - 2 Turns Remaining]`.
4. **Sector Console Keycard Slots:** Two check-boxes: `[ ] Console Alpha`, `[ ] Console Beta`.

#### D. Turn Structure & Simulation Algorithm
Each turn in the paper prototype models 5 seconds of real-time gameplay across 4 distinct phases:

1. **Phase 1: Player Action Phase (2 Action Points - AP):**
   - *Thrust Move (1 AP):* Move 1 tile forward in current vector.
   - *Rotate / Aim (0 AP):* Rotate player orientation and directional light cone.
   - *Toggle Flashlight (1 AP):* Flip state between ON and OFF.
   - *Hack Console (1 AP):* If adjacent to unhacked `[C]`, place a progress token on console card.
2. **Phase 2: Detection & Raycasting Phase:**
   - If Flashlight is `ON`, trace a 3-tile straight line from the player's front facing.
   - If *The Sire* is within the illuminated tiles and unobstructed by `[#]`, *The Sire* changes state from **Patrol** to **Hunting**.
3. **Phase 3: Alien AI Phase:**
   - **The Infant:** Rolls $1\text{d}6$ for drift direction; moves 2 tiles towards the nearest noise or active light source. If it enters player's tile $\rightarrow$ inflicts *Neural Numbness* card and vanishes into nearest `[V]`.
   - **The Sire:** 
     - *Patrol Mode:* Moves 1 tile along predetermined bulkhead loop.
     - *Hunting Mode:* Moves 2 tiles straight towards player's last illuminated position. If it enters player's tile $\rightarrow$ **Player Demise (Game Over)**.
4. **Phase 4: Environment & End-of-Turn Phase:**
   - Check oxygen/power trackers.
   - Decrement stun/numb counters if active.
   - If both consoles are completed, flip `[D-Exit]` to `[UNLOCKED]`.

---

```
========================================================================================
TASK 3: PITCH PRESENTATION & GAMEPLAY WALKTHROUGH
========================================================================================
```

### 4.7 3–5 Minute Pitch Presentation Script

```
----------------------------------------------------------------------------------------
PITCH SCRIPT: "ECHOES OF ASTERION"
Presenter: Dr. Aris Thorne Simulation / Lead Game Designer
Duration: ~4 Minutes
----------------------------------------------------------------------------------------
[SLIDE 1: HOOK & TITLE]
"Imagine being trapped inside a dying, zero-gravity research vessel adrift in deep space. 
The power is dead. The corridors are pitch black. You have a flashlight on your suit, 
but there is a terrifying catch: you cannot complete your mission without light, but 
turning it on reveals your location to an apex alien predator that kills on sight. 
Welcome to 'Echoes of Asterion'."

[SLIDE 2: GENRE, PLATFORM & AUDIENCE]
"'Echoes of Asterion' is a sci-fi stealth-survival horror experience built for PC and consoles. 
Targeted at tactical horror enthusiasts who love titles like 'Alien: Isolation' and 'Iron Lung', 
our game is engineered from the ground up with low-poly, high-atmosphere aesthetics, 
enabling ultra-smooth performance even on modest student laptops and low-end GPUs without 
sacrificing dread or immersion."

[SLIDE 3: CORE MECHANICS & THE MDA TRIANGLE]
"At the heart of our gameplay is our dual-threat AI ecosystem paired with zero-G physics. 
Players navigate 10 escalating shuttle sectors, each requiring the activation of two primary 
blue power consoles. But players must balance two opposing threats:
First, 'The Infant'—a rapid, blind organism that latches onto you and paralyzes your suit controls.
Second, 'The Sire'—a towering, lethal apex predator that is blind in total darkness, but tracks 
your flashlight beam across entire corridors. 
Mechanically, this creates a dynamic of high-stakes information management: every second you 
illuminate a terminal is a second you invite death."

[SLIDE 4: PAPER PROTOTYPE VALIDATION & UX]
"Using our interactive paper prototype—featuring modular 6x6 sector boards, transparent light-cone 
overlays, and dynamic AI token decks—we rigorously playtested our turn economy. We proved that 
the 45-second paralysis dynamic turns an otherwise non-lethal creature into an unbearable panic 
engine when the lethal Sire is patrolling one room over. Physical playtesting enabled us to fine-tune 
line-of-sight sightlines and terminal placements before touching Unity code."

[SLIDE 5: PRODUCTION VISION & CONCLUSION]
"With low draw-call modular geometry, procedural sector generation, and deeply psychological sound design, 
'Echoes of Asterion' offers a terrifying, replayable indie horror experience. Thank you, and I now 
invite you to witness a live paper prototype walkthrough!"
----------------------------------------------------------------------------------------
```

### 4.8 Step-by-Step Sample Gameplay Scenario Walkthrough

To demonstrate the viability of the paper prototype, here is an annotated sample playtest conducted during the lab session on **Sector 03 (Hydroponics Bay)**:

```
[BOARD STATE SETUP]
- Player starts at Tile (1,1) facing NORTH. Flashlight is OFF.
- Console Alpha located at (3,2); Console Beta located at (4,5).
- Exit Blast Door at (1,6) [LOCKED].
- Infant Alien lurking at Vent (5,6); The Sire patrolling corridor at (6,3).

========================================================================================
TURN 1: SILENT APPROACH
========================================================================================
- Player Action (2 AP): 
  * Move 1 tile North to (2,1) [1 AP].
  * Move 1 tile North to (3,1) [1 AP].
- Flashlight Status: OFF.
- Detection Phase: No light emitted. Sire remains in PATROL mode.
- AI Phase: 
  * Infant rolls 3 -> moves 1 tile West to (4,6).
  * Sire advances 1 tile North along patrol path to (6,4).
- Outcome: Player maintains stealth; darkness prevents spotting Console Alpha coordinates.

========================================================================================
TURN 2: THE FATAL GLIMPSE (RISK TAKEN)
========================================================================================
- Player Action (2 AP):
  * Toggle Flashlight ON [1 AP]. Transparent light cone illuminates Tiles (3,2), (3,3), (3,4).
  * Console Alpha at (3,2) is revealed!
  * Player steps East to (3,2) adjacent to Console [1 AP].
- Detection Phase: 
  * Light beam extends down the corridor. Sire at (6,4) has clear Line-of-Sight into the beam!
  * Sire token changes state: PATROL -> HUNTING.
- AI Phase:
  * Sire charges 2 tiles towards the origin of light -> Moves to (4,4).
  * Infant hears thruster vibration -> darts 2 tiles West to (2,6).
- Outcome: Extreme tension! Sire is only 2 tiles away.

========================================================================================
TURN 3: THE COMBO OF TERROR (STUNNED IN THE DARK)
========================================================================================
- Player Action (2 AP):
  * Instantly Toggle Flashlight OFF [1 AP] (Killing light to break Sire tracking).
  * Interact with Console Alpha [1 AP] -> Console Alpha Hacked (1/2 complete).
- Detection Phase: Sire loses visual light beam, but remembers last known coordinate (3,2).
- AI Phase:
  * Infant darts into Tile (3,2) -> Collides with Player!
  * Infant attaches to helmet -> Player receives [NEURAL NUMBNESS - 2 TURNS] card.
  * Sire moves 1 tile blind into (3,3), stopping directly adjacent to player in pitch darkness!
- Outcome: Player is completely paralyzed for 2 turns. Sire is 1 tile away breathing in the dark. 
  Because flashlight is OFF, Sire cannot see the player!

========================================================================================
TURN 4: ESCAPE & RESOLUTION
========================================================================================
- Player State: Numbness tick 1 resolves. Player forced to skip action.
- AI Phase: Sire performs random search roll -> drifts away to (2,3).
- Turn 5: Numbness clears. Player silently drifts East to (4,5), completes Console Beta, 
  unlocks blast door, and escapes into Sector 04 airlock!
```

---

## 5. DESIGN EVALUATION, PLAYTEST FEEDBACK & ITERATION

| Tested Feature | Observed Problem / Feedback | Iterative Design Solution Implemented |
| :--- | :--- | :--- |
| **Flashlight Battery** | In early tests, players kept the light on continuously because battery had 50 turns capacity. | Reduced battery capacity to 10 ticks and introduced automatic flicker under alien proximity. |
| **The Infant Encounter** | Players thought the Infant was annoying because it didn't kill them. | Added the interaction where Infant's paralysis makes you completely defenseless against the lethal Sire stalking nearby. |
| **Console Hacking** | Standing still at consoles felt static. | Added a directional line-of-sight requirement so players must face away from the door to hack, leaving their back blind. |
| **Zero-G Inertia** | Pure frictionless sliding was too difficult to calculate on paper. | Simplified to 1-tile drift per turn with free rotation at start of turn. |

---

## 6. LEARNING OUTCOMES & CONCLUSION

### 6.1 Practical Learning Outcomes Achieved
1. **Application of MDA Framework:** Successfully mapped formal mathematical and physical rules (Mechanics) to emerging player stealth behaviors (Dynamics) that evoked genuine suspense and fear (Aesthetics).
2. **Rapid Paper Prototyping:** Constructed a low-cost, fully functional tabletop prototype that simulated real-time 3D Unity gameplay mechanics with zero code dependency.
3. **Pacing & Balance Validation:** Identified crucial design flaws in enemy detection cones and resource economy prior to full digital asset implementation in Unity.
4. **Professional Communication:** Formulated a concise, persuasive 3–5 minute pitch presentation and scenario walkthrough tailored for industry stakeholders and technical evaluation.

### 6.2 Conclusion
Practical 2 demonstrated the indispensable value of paper prototyping in modern game engineering. By converting complex systems—such as zero-gravity vector movement, directional lighting cones, and multi-tier enemy AI—into tactile paper components, core mechanics were balanced and stress-tested effectively. *Echoes of Asterion* stands fully validated as an original, engaging, and mechanically sound game design ready for digital production.

---
**Faculty Signature:** ____________________  
**Date of Submission:** ____________________  
**Marks Awarded:** ______ / 10  
