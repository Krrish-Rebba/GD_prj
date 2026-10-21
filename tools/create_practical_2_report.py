from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "Practical_2_Paper_Prototype_Lab_Report.docx"

NAVY = "0B1D2A"
TEAL = "1B6B7A"
MIST = "F0F5F5"
INK = "1E2933"
MUTED = "5B6870"
BORDER_COLOR = "D0DCDD"

def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), fill)
    tc_pr.append(shd)

def set_cell_margins(cell, top=100, start=140, bottom=100, end=140):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar')
        tcPr.append(tcMar)
    for side, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tcMar.find(qn(f'w:{side}'))
        if node is None:
            node = OxmlElement(f'w:{side}')
            tcMar.append(node)
        node.set(qn('w:w'), str(value))
        node.set(qn('w:type'), 'dxa')

def set_table_borders(table):
    tblPr = table._tbl.tblPr
    tblBorders = OxmlElement('w:tblBorders')
    for border_name in ['top', 'left', 'bottom', 'right', 'insideH', 'insideV']:
        border = OxmlElement(f'w:{border_name}')
        border.set(qn('w:val'), 'single')
        border.set(qn('w:sz'), '4')
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), BORDER_COLOR)
        tblBorders.append(border)
    tblPr.append(tblBorders)

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    elem = OxmlElement('w:tblHeader')
    elem.set(qn('w:val'), 'true')
    trPr.append(elem)

def set_fixed_width(table, widths):
    table.autofit = False
    tblPr = table._tbl.tblPr
    tblW = tblPr.first_child_found_in('w:tblW')
    if tblW is None:
        tblW = OxmlElement('w:tblW')
        tblPr.append(tblW)
    total_w = sum(widths)
    tblW.set(qn('w:w'), str(total_w))
    tblW.set(qn('w:type'), 'dxa')
    layout = OxmlElement('w:tblLayout')
    layout.set(qn('w:type'), 'fixed')
    tblPr.append(layout)
    grid = table._tbl.tblGrid
    for gc, width in zip(grid.gridCol_lst, widths):
        gc.set(qn('w:w'), str(width))
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = tcPr.first_child_found_in('w:tcW')
            if tcW is None:
                tcW = OxmlElement('w:tcW')
                tcPr.append(tcW)
            tcW.set(qn('w:w'), str(width))
            tcW.set(qn('w:type'), 'dxa')

def font(run, size=11, color=INK, bold=False, italic=False, name='Calibri'):
    run.font.name = name
    run._element.rPr.rFonts.set(qn('w:ascii'), name)
    run._element.rPr.rFonts.set(qn('w:hAnsi'), name)
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    run.bold = bold
    run.italic = italic

def add_p(doc, text="", style='Normal', after=6, before=0, color=INK, align=None, bold=False, italic=False, size=11):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.15
    if align is not None:
        p.alignment = align
    if text:
        r = p.add_run(text)
        font(r, size=size, color=color, bold=bold, italic=italic)
    return p

def heading(doc, text, level=1):
    p = doc.add_paragraph(style=f'Heading {level}')
    p.paragraph_format.keep_with_next = True
    sizes = {1: 15, 2: 12.5, 3: 11.5}
    colors = {1: TEAL, 2: NAVY, 3: TEAL}
    befores = {1: 14, 2: 10, 3: 6}
    afters = {1: 6, 2: 4, 3: 2}
    p.paragraph_format.space_before = Pt(befores.get(level, 6))
    p.paragraph_format.space_after = Pt(afters.get(level, 4))
    r = p.add_run(text)
    font(r, sizes.get(level, 11), colors.get(level, INK), bold=True)
    return p

def add_callout(doc, label, body, fill=MIST):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_fixed_width(table, [9360])
    cell = table.cell(0, 0)
    set_cell_shading(cell, fill)
    set_cell_margins(cell, 120, 160, 120, 160)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    r1 = p.add_run(label + ": ")
    font(r1, 10, TEAL, bold=True)
    r2 = p.add_run(body)
    font(r2, 10, INK)
    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_after = Pt(4)
    p_spacer.paragraph_format.space_before = Pt(0)

def build_docx():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)
    section.header_distance = Inches(0.4)
    section.footer_distance = Inches(0.4)

    # Styles
    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Calibri'
    normal._element.rPr.rFonts.set(qn('w:ascii'), 'Calibri')
    normal._element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri')
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor.from_string(INK)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.15

    # Header
    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_hdr = header.add_run('ETCS406: GAME DEVELOPMENT  |  PRACTICAL 2: PAPER PROTOTYPE')
    font(r_hdr, 8.5, MUTED, bold=True)

    # Title block
    p_top = add_p(doc, "LAB MANUAL EXPERIMENT / PRACTICAL RECORD", after=2, before=0, color=TEAL, align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=11)
    p_main = add_p(doc, "Practical 2: Paper Prototype of an Original Game Idea", after=4, before=2, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=18)
    p_sub = add_p(doc, "Featured Project: Echoes of Asterion (Zero-G Sci-Fi Stealth Horror)", after=12, before=0, color=MUTED, align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=11)

    # Metadata Table
    meta_table = doc.add_table(rows=4, cols=4)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_fixed_width(meta_table, [2340, 2340, 2340, 2340])
    set_table_borders(meta_table)
    
    meta_data = [
        [("Course Code", True), ("ETCS406", False), ("Course Title", True), ("Game Development", False)],
        [("Program", True), ("B. Tech CSE", False), ("Semester", True), ("VII", False)],
        [("Lab Hours", True), ("4 Hours", False), ("Credits", True), ("01", False)],
        [("Experiment No.", True), ("Practical 02", False), ("Target Engine", True), ("Unity 6.5 / Low-Poly Target", False)]
    ]
    
    for r_idx, row in enumerate(meta_data):
        for c_idx, (text, is_bold) in enumerate(row):
            cell = meta_table.cell(r_idx, c_idx)
            set_cell_margins(cell, 80, 100, 80, 100)
            if is_bold:
                set_cell_shading(cell, MIST)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            r = p.add_run(text)
            font(r, 10, NAVY if is_bold else INK, bold=is_bold)
            
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Section 1: Objective
    heading(doc, "1. Objective", level=1)
    add_p(doc, "To conceptualize and design a comprehensive paper prototype of an original game idea (Echoes of Asterion), incorporating rigorously defined rules, movement mechanics, characters, environmental interactions, and win/loss conditions. The paper prototype is physically playtested and structured into an industry-standard 3–5 minute pitch presentation simulating real-world game development ideation and communication.")

    # Section 2: Pre-requisites & Learning Outcomes
    heading(doc, "2. Pre-requisites & Learning Outcomes", level=1)
    add_p(doc, "Pre-requisites Covered:", bold=True, color=NAVY)
    for req in [
        "Understanding of core game genres (Survival Horror, Stealth, Puzzle Navigation) and player psychological pacing.",
        "Familiarity with the MDA Framework (Mechanics -> Dynamics -> Aesthetics) for system design.",
        "Spatial sketching, low-fidelity board layout design, and turn-based simulation rules.",
        "Exposure to the Unity Engine interface and rapid prototyping translation workflows."
    ]:
        p = add_p(doc, f"•  {req}", after=3)
        p.paragraph_format.left_indent = Inches(0.2)

    add_p(doc, "Learning Outcomes Achieved:", bold=True, color=NAVY, before=6)
    for out in [
        "Applied foundational game design principles to ideate an original zero-gravity stealth horror concept.",
        "Created a tangible, multi-component paper prototype modeling line-of-sight lighting, zero-G inertia, and dual AI behaviors.",
        "Delivered a structured pitch presentation walking through live playtest scenarios and mechanics dynamics.",
        "Evaluated core game loops, identified critical flaws during tabletop simulation, and documented iterative solutions."
    ]:
        p = add_p(doc, f"•  {out}", after=3)
        p.paragraph_format.left_indent = Inches(0.2)

    # Section 3: Materials Required
    heading(doc, "3. Materials Required", level=1)
    add_p(doc, "• A4 Sheets & Cardstock (Used for 6x6 modular sector grid boards and UI dashboards)\n• Colored Fine-liners & Highlighters (For wall bulkheads, blue consoles, and hazard nodes)\n• Card Tokens & Standees (Player Engineer, Infant Xenomorph, Sire Predator, Console tokens, Battery counters)\n• Transparent Triangular Cutout (Simulating the 3-tile directional flashlight beam)\n• Six-Sided Die (1d6) for random alien drift and zero-gravity vector turbulence.")

    # Section 4: Task 1
    heading(doc, "4. Task 1: Ideation and Concept Development", level=1)
    
    heading(doc, "4.1 Game Concept & Narrative Premise", level=2)
    add_p(doc, "Title: Echoes of Asterion: Zero-G Extraction", bold=True, color=TEAL)
    add_p(doc, "Genre: First-Person Sci-Fi Stealth Survival Horror / Zero-G Tactical Puzzle")
    add_p(doc, "Setting & Story: Set aboard the deep-space research vessel USSC Asterion-IV, drifting silently in deep orbit following a biological breach from a comet sampling expedition. The player assumes the role of Dr. Aris Thorne, the sole surviving systems engineer. With primary power knocked offline, the player must navigate through 10 zero-gravity shuttle sectors—from the Sample Laboratory to the Command Deck—to restore emergency power and launch the escape pod.")
    
    heading(doc, "4.2 Target Audience & Platform Strategy", level=2)
    add_p(doc, "• Target Audience: Core gamers (Ages 16–35) seeking high-tension, cerebral survival horror and tactical information management (fans of Alien: Isolation, Dead Space, and Signalis).\n• Target Platform: PC and Console. Engine architecture is specifically tailored for low-draw-call performance on entry-level student laptops and modest GPUs via low-poly asset pipelines and dynamic lighting tricks.")

    heading(doc, "4.3 The MDA Framework Analysis", level=2)
    mda_table = doc.add_table(rows=4, cols=3)
    mda_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_fixed_width(mda_table, [2500, 3400, 3460])
    set_table_borders(mda_table)
    set_repeat_table_header(mda_table.rows[0])
    
    mda_headers = ["Layer", "System Components in Game", "Player Experience & Pacing"]
    for c_idx, h_text in enumerate(mda_headers):
        cell = mda_table.cell(0, c_idx)
        set_cell_shading(cell, NAVY)
        set_cell_margins(cell, 100, 120, 100, 120)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        font(r, 10, "FFFFFF", bold=True)
        
    mda_rows = [
        ("Mechanics (Rules & Code)", "Zero-G thruster vectors; Flashlight ON/OFF toggle; 2 Blue Consoles per sector; 2 AI enemy types (Infant = Sound/Numb, Sire = Light/Lethal).", "Provides clear mathematical constraints and predictable enemy response rules."),
        ("Dynamics (Emergent Play)", "Risk-Reward dilemma: Player must illuminate dark rooms to find terminals, but lighting directly exposes them to the lethal Sire; Infant paralysis creates panic.", "Forces high-tension tactical pauses, route memorization, and stealth hiding in pitch black."),
        ("Aesthetics (Player Emotions)", "Suspense, Claustrophobia, Dread, Vulnerability, and Intellectual Satisfaction upon successful terminal override and escape.", "Transforms simple navigation into an intense, heartbeat-driven atmospheric experience.")
    ]
    
    for r_idx, row_vals in enumerate(mda_rows, start=1):
        for c_idx, val in enumerate(row_vals):
            cell = mda_table.cell(r_idx, c_idx)
            set_cell_margins(cell, 80, 100, 80, 100)
            if c_idx == 0:
                set_cell_shading(cell, MIST)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(val)
            font(r, 9.5, NAVY if c_idx == 0 else INK, bold=(c_idx == 0))
            
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    heading(doc, "4.4 Character & Enemy AI Profiles", level=2)
    add_p(doc, "1. Dr. Aris Thorne (Player Character): Systems engineer in EVA suit. Equipped with directional suit thrusters and a high-intensity shoulder light. High vulnerability (no offensive weapons).\n2. The Infant (Juvenile Stalker): Fast, blind, attracted to noise and heavy thrusters. Non-lethal attack: latches onto the suit visor, inflicting Neural Numbness (45-second stun / 2-turn lock), disabling controls.\n3. The Sire (The Father / Apex Predator): A massive, armored xenomorph. Totally blind in complete darkness, but possesses hyper-sensitive ocular receptors that lock onto any active light beam or reflections. Contact results in instant demise.")

    # Section 5: Task 2
    heading(doc, "5. Task 2: Paper Prototype Creation & Tabletop Rules", level=1)
    
    heading(doc, "5.1 Physical Layout & Component Design", level=2)
    add_p(doc, "The paper prototype translates 3D real-time mechanics into a modular 6x6 tabletop grid simulating individual shuttle sectors:")
    add_callout(doc, "SECTOR 03 TABLETOP GRID MAP", 
"""[D-Exit]   [ . ]       [ . ]       [ . ]       [V-Vent]    [ . ]
[ . ]      [# Wall]    [# Wall]    [ . ]       [ . ]       [ . ]
[ . ]      [C-Console1][ . ]       [ . ]       [# Wall]    [ . ]
[ . ]      [ . ]       [ . ]       [ . ]       [C-Console2][ . ]
[ . ]      [# Wall]    [ . ]       [# Wall]    [ . ]       [ . ]
[P-Start]  [ . ]       [ . ]       [ . ]       [ . ]       [ . ]
[LIGHT CONE OVERLAY: 3-Tile Transparent Wedge attached to Player orientation]""")

    heading(doc, "5.2 Paper UI / HUD Overlay", level=2)
    add_p(doc, "• Flashlight Dial: Two-sided card (ON / OFF).\n• Battery / Oxygen Track: 10-point tick sheet representing life support and suit power.\n• Neural Status Indicator: NORMAL vs. NUMBED (Frozen for 2 rounds).\n• Keycard Console Checkboxes: Track progress of Console Alpha and Console Beta.")

    heading(doc, "5.3 Turn-Based Tabletop Rulebook", level=2)
    add_p(doc, "Every round consists of 4 sequential phases simulating 5 seconds of real-time gameplay:")
    for phase, desc in [
        ("Phase 1: Player Action (2 Action Points)", "Spend AP on Thrust Move (1 tile), Rotate Facing (0 AP), Toggle Flashlight (1 AP), or Hack Adjacent Console (1 AP)."),
        ("Phase 2: Light & Detection Raycast", "If flashlight is ON, trace a straight 3-tile beam. If Sire is in line-of-sight, change Sire state from PATROL to HUNTING."),
        ("Phase 3: Alien Response Phase", "Infant rolls 1d6 for drift movement toward noise. Sire moves 1 tile if on Patrol, or charges 2 tiles straight if Hunting."),
        ("Phase 4: Environmental & Hazard Phase", "Resolve life-support battery tick; resolve stun counters; check exit blast door unlock condition.")
    ]:
        p = add_p(doc, f"•  {phase}: {desc}", after=3)
        p.paragraph_format.left_indent = Inches(0.2)

    # Section 6: Task 3
    heading(doc, "6. Task 3: Pitch Presentation & Playtest Walkthrough", level=1)
    
    heading(doc, "6.1 Pitch Presentation Slide Deck & Script", level=2)
    pitch_table = doc.add_table(rows=6, cols=3)
    pitch_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_fixed_width(pitch_table, [1800, 3200, 4360])
    set_table_borders(pitch_table)
    set_repeat_table_header(pitch_table.rows[0])
    
    p_headers = ["Slide No. & Title", "Visual Layout / On-Screen Content", "Spoken Pitch Script (Verbatim)"]
    for c_idx, h_text in enumerate(p_headers):
        cell = pitch_table.cell(0, c_idx)
        set_cell_shading(cell, NAVY)
        set_cell_margins(cell, 100, 120, 100, 120)
        p = cell.paragraphs[0]
        r = p.add_run(h_text)
        font(r, 10, "FFFFFF", bold=True)
        
    p_rows = [
        ("Slide 1: Hook & Logline", "Hero art of dark space shuttle; glowing red alien silhouette. Title: ECHOES OF ASTERION.", "'Imagine being trapped in a zero-gravity research vessel adrift in deep space. The power is dead, and the corridors are pitch black. You have a flashlight, but there is a terrifying catch: you cannot survive without light, but turning it on reveals your location to an apex predator that kills instantly. Welcome to Echoes of Asterion.'"),
        ("Slide 2: Target Audience & Tech", "Low-poly sci-fi renders; comparison chart highlighting 60+ FPS on entry-level hardware.", "'Echoes of Asterion is a first-person stealth horror game for PC and console. Targeted at tactical horror fans who love Alien: Isolation and Iron Lung, our low-draw-call pipeline ensures seamless 60 FPS performance on student laptops without losing a shred of dread.'"),
        ("Slide 3: Mechanics & Dual AI", "MDA Diagram; breakdown of Infant (Stun/Sound) vs. Sire (Lethal/Light).", "'Players navigate 10 escalating sectors to hack pairs of blue consoles. The core tension lies in our dual-AI ecosystem: The Infant paralyzes you when startled, leaving you helpless in the dark, while The Sire is a lethal hunter that tracks your flashlight beam across entire rooms.'"),
        ("Slide 4: Paper Prototype Validation", "Photographs of physical 6x6 grid board, tokens, and transparent light cone overlays.", "'Using our physical paper prototype, we rigorously tested player decision-making. We validated that the 45-second paralysis creates unbearable tension when the lethal predator is patrolling just one room away, perfecting our game balance before writing code.'"),
        ("Slide 5: Conclusion & Call to Action", "Roadmap: Unity 6.5 prototype -> Modular asset replacement -> Steam/itch.io release.", "'With low memory overhead, procedural level progression, and relentless atmosphere, Echoes of Asterion proves that true horror lives in the choices you make in the dark. Thank you!'")
    ]
    
    for r_idx, row_vals in enumerate(p_rows, start=1):
        for c_idx, val in enumerate(row_vals):
            cell = pitch_table.cell(r_idx, c_idx)
            set_cell_margins(cell, 80, 100, 80, 100)
            if c_idx == 0:
                set_cell_shading(cell, MIST)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(val)
            font(r, 9.5, NAVY if c_idx == 0 else INK, bold=(c_idx == 0), italic=(c_idx == 2))
            
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    heading(doc, "6.2 Step-by-Step Tabletop Playtest Scenario", level=2)
    add_callout(doc, "PLAYTEST WALKTHROUGH: SECTOR 03 (HYDROPONICS)",
"""• Turn 1 (Stealth Entry): Player starts at (1,1). Flashlight OFF. Spends 2 AP drifting North to (3,1). Sire is patrolling at (6,4). No detection occurs.
• Turn 2 (Calculated Risk): Player toggles Flashlight ON to locate Console Alpha at (3,2). The light beam illuminates down the corridor. Sire at (6,4) sees the beam and enters HUNTING mode! Sire charges 2 tiles to (4,4).
• Turn 3 (Panic & Synergy): Player cuts flashlight OFF immediately and hacks Console Alpha. Infant hears the thrusters, darts out of vent (5,6) and collides with Player! Player is given NEURAL NUMBNESS (2 turns stunned). Sire moves blind to (3,3), breathing 1 tile away in pitch black darkness.
• Turn 4-5 (Recovery & Extraction): Sire fails detection roll and drifts away to (2,3). Player recovers from stun, hacks Console Beta at (4,5), unlocks blast door, and escapes into Sector 04!""")

    # Section 7: Feedback & Iteration
    heading(doc, "7. Design Evaluation & Playtest Iterations", level=1)
    
    iter_table = doc.add_table(rows=5, cols=3)
    iter_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_fixed_width(iter_table, [2400, 3400, 3560])
    set_table_borders(iter_table)
    set_repeat_table_header(iter_table.rows[0])
    
    i_headers = ["Tested Feature", "Observed Flaw in Playtest", "Iterative Design Improvement"]
    for c_idx, h_text in enumerate(i_headers):
        cell = iter_table.cell(0, c_idx)
        set_cell_shading(cell, NAVY)
        set_cell_margins(cell, 100, 120, 100, 120)
        p = cell.paragraphs[0]
        r = p.add_run(h_text)
        font(r, 10, "FFFFFF", bold=True)
        
    i_rows = [
        ("Flashlight Battery", "Players kept flashlight ON continuously because battery was too generous (50 turns).", "Reduced capacity to 10 ticks and introduced automatic flicker under alien proximity."),
        ("The Infant AI", "Playtesters felt the Infant was negligible because it was non-lethal.", "Added synergistic vulnerability: Infant paralysis immobilizes the player right as the lethal Sire stalks nearby."),
        ("Console Interaction", "Hacking felt passive and unengaging.", "Required facing away from doors during hack, creating blind spots that invite paranoia."),
        ("Zero-G Inertia", "Complex physics drift was cumbersome to calculate on paper.", "Streamlined into discrete 1-tile vector drifts with free rotation phase.")
    ]
    
    for r_idx, row_vals in enumerate(i_rows, start=1):
        for c_idx, val in enumerate(row_vals):
            cell = iter_table.cell(r_idx, c_idx)
            set_cell_margins(cell, 80, 100, 80, 100)
            if c_idx == 0:
                set_cell_shading(cell, MIST)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            r = p.add_run(val)
            font(r, 9.5, NAVY if c_idx == 0 else INK, bold=(c_idx == 0))
            
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Section 8: Conclusion & Sign-off
    heading(doc, "8. Conclusion & Learning Assessment", level=1)
    add_p(doc, "Practical 2 successfully demonstrated the vital role of physical paper prototyping in iterative game development. By abstracting complex 3D zero-gravity physics, lighting raycasts, and dual-state AI logic into tactile board game elements, critical design vulnerabilities were identified and resolved before production in Unity. The resulting design of Echoes of Asterion is balanced, highly atmospheric, and primed for full digital implementation.")

    doc.add_paragraph().paragraph_format.space_after = Pt(14)

    # Sign-off block
    sign_table = doc.add_table(rows=1, cols=3)
    sign_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_fixed_width(sign_table, [3120, 3120, 3120])
    for c_idx, text in enumerate(["Faculty Signature: __________________", "Date: __________________", "Marks Awarded: ______ / 10"]):
        cell = sign_table.cell(0, c_idx)
        set_cell_margins(cell, 60, 60, 60, 60)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(text)
        font(r, 10, MUTED, bold=True)

    doc.save(str(OUT))
    print("Successfully generated Practical_2_Paper_Prototype_Lab_Report.docx")

if __name__ == "__main__":
    build_docx()
