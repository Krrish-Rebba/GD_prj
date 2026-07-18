from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_BREAK
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "Echoes_of_Asterion_Game_Design_Report_Revised.docx"

NAVY = "0B1D2A"
TEAL = "2E8B8B"
MIST = "EAF2F2"
INK = "1E2933"
MUTED = "5B6870"
RED = "8C2F39"

def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), fill); tc_pr.append(shd)

def set_cell_margins(cell, top=100, start=140, bottom=100, end=140):
    tc = cell._tc; tcPr = tc.get_or_add_tcPr(); tcMar = tcPr.first_child_found_in('w:tcMar')
    if tcMar is None:
        tcMar = OxmlElement('w:tcMar'); tcPr.append(tcMar)
    for side, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tcMar.find(qn(f'w:{side}'))
        if node is None:
            node = OxmlElement(f'w:{side}'); tcMar.append(node)
        node.set(qn('w:w'), str(value)); node.set(qn('w:type'), 'dxa')

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr(); elem = OxmlElement('w:tblHeader'); elem.set(qn('w:val'), 'true'); trPr.append(elem)

def set_fixed_width(table, widths):
    table.autofit = False
    tblPr = table._tbl.tblPr
    tblW = tblPr.first_child_found_in('w:tblW')
    if tblW is None: tblW = OxmlElement('w:tblW'); tblPr.append(tblW)
    tblW.set(qn('w:w'), '9360'); tblW.set(qn('w:type'), 'dxa')
    layout = OxmlElement('w:tblLayout'); layout.set(qn('w:type'), 'fixed'); tblPr.append(layout)
    grid = table._tbl.tblGrid
    for gc, width in zip(grid.gridCol_lst, widths): gc.set(qn('w:w'), str(width))
    for row in table.rows:
        for cell, width in zip(row.cells, widths):
            tcPr = cell._tc.get_or_add_tcPr(); tcW = tcPr.first_child_found_in('w:tcW')
            tcW.set(qn('w:w'), str(width)); tcW.set(qn('w:type'), 'dxa')

def font(run, size=11, color=INK, bold=False, italic=False):
    run.font.name = 'Calibri'; run._element.rPr.rFonts.set(qn('w:ascii'), 'Calibri'); run._element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri')
    run.font.size = Pt(size); run.font.color.rgb = RGBColor.from_string(color); run.bold = bold; run.italic = italic

def add_text(doc, text, style='Normal', after=8, before=0, color=INK, align=None):
    p = doc.add_paragraph(style=style); p.paragraph_format.space_before = Pt(before); p.paragraph_format.space_after = Pt(after); p.paragraph_format.line_spacing = 1.15
    if align is not None: p.alignment = align
    r = p.add_run(text); font(r, 11, color)
    return p

def heading(doc, text, level=1):
    p = doc.add_paragraph(style=f'Heading {level}'); p.paragraph_format.keep_with_next = True
    r = p.add_run(text); font(r, 16 if level == 1 else 13, TEAL if level < 3 else NAVY, bold=True)
    return p

def title(doc, text, subtitle=None):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(132); p.paragraph_format.space_after = Pt(10); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('GAME DESIGN REPORT'); font(r, 11, TEAL, bold=True)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(10); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text); font(r, 30, NAVY, bold=True)
    if subtitle:
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(28); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(subtitle); font(r, 14, MUTED, italic=True)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(6)
    r = p.add_run('A single-player zero-gravity stealth-horror experience'); font(r, 11, TEAL, bold=True)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('Unity 6.5 | Low-end laptop target | Concept and production report'); font(r, 10, MUTED)

def add_callout(doc, label, body):
    table = doc.add_table(rows=1, cols=1); table.alignment = WD_TABLE_ALIGNMENT.CENTER; set_fixed_width(table, [9360])
    cell = table.cell(0, 0); set_cell_shading(cell, MIST); set_cell_margins(cell, 150, 180, 150, 180)
    p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(2)
    r = p.add_run(label.upper() + '  '); font(r, 10, TEAL, bold=True)
    r = p.add_run(body); font(r, 10.5, INK)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(1); section.bottom_margin = Inches(1); section.left_margin = Inches(1); section.right_margin = Inches(1)
section.header_distance = Inches(.49); section.footer_distance = Inches(.49)

styles = doc.styles
normal = styles['Normal']; normal.font.name = 'Calibri'; normal._element.rPr.rFonts.set(qn('w:ascii'), 'Calibri'); normal._element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri'); normal.font.size = Pt(11); normal.font.color.rgb = RGBColor.from_string(INK)
normal.paragraph_format.space_after = Pt(8); normal.paragraph_format.line_spacing = 1.15
for name, size, color, before, after in [('Heading 1',16,TEAL,18,10), ('Heading 2',13,TEAL,12,6), ('Heading 3',12,NAVY,8,4)]:
    st = styles[name]; st.font.name='Calibri'; st.font.size=Pt(size); st.font.color.rgb=RGBColor.from_string(color); st.font.bold=True; st.paragraph_format.space_before=Pt(before); st.paragraph_format.space_after=Pt(after)

header = section.header.paragraphs[0]; header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = header.add_run('ECHOES OF ASTERION  |  DESIGN REPORT'); font(r, 8.5, MUTED, bold=True)
footer = section.footer.paragraphs[0]; footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = footer.add_run('Asterion Recovery Project  •  Confidential concept document'); font(r, 8.5, MUTED)

title(doc, 'ECHOES OF ASTERION', 'A survival-horror escape through a dying research shuttle')
add_callout(doc, 'Design promise', 'The player is never asked to outrun a monster; they must read a dark, silent ship and survive a family of aliens that are watching, learning, and closing in.')
doc.add_page_break()

heading(doc, '1. Executive Summary')
add_text(doc, 'Echoes of Asterion is a first-person, single-player stealth-horror game set aboard a research shuttle drifting above deep space. The entire game takes place in one continuous level: a damaged vessel that begins in the laboratory and winds through medical, habitation, engineering, navigation, and finally the command center and escape pod. Progress is measured through story-driven milestones, not separate levels. Each completed milestone becomes the player\'s new recovery point if they are caught.')
add_text(doc, 'The intended feeling is tense but approachable. Fear comes from uncertainty, sound, darkness, and the uneasy behavior of a newborn alien rather than constant combat. The player has no weapon. Their strongest tool is the suit flashlight, but light is also dangerous: the adult alien can only properly track a lit target. Darkness is therefore shelter, misdirection, and a deliberate choice.')

heading(doc, '2. Core Game Idea')
add_text(doc, 'The player is the final surviving recovery specialist aboard the Asterion. A mission to retrieve asteroid samples has uncovered something far older: a frozen alien parent and two eggs sealed inside a fragment from a destroyed world. The parent awakens slowly and watches the crew. When one egg is mishandled and breaks, the parent erupts into a lethal defensive rampage. The second egg hatches later, and its child attaches itself to the player out of curiosity, fear, and instinct.')
add_callout(doc, 'Player fantasy', 'Drift through a dark spacecraft, repair a path to safety, and learn when being unseen is more valuable than seeing clearly.')

heading(doc, '3. Storyline')
heading(doc, 'Arrival: the impossible sample', 2)
add_text(doc, 'Asterion is returning from a routine asteroid-recovery operation. In the laboratory, the crew discovers that the recovered rock is not natural debris. Its mineral composition and internal voids indicate that it was torn from a planet shattered long ago. Inside the core is a frozen, humanoid alien curled around two pale eggs.')
heading(doc, 'The breach', 2)
add_text(doc, 'The specimen is moved into containment. As the crew runs scans, the alien begins to wake. It does not attack. It studies lights, voices, glass, and the crew gathered around its eggs. A hurried technician attempts to separate one egg for analysis. The shell fractures. The alien sees it happen and the ship goes dark under a sudden, violent response. Doors lock, systems fail, and most of the crew are lost in minutes.')
heading(doc, 'The child', 2)
add_text(doc, 'The second egg survives and hatches into a small alien. Unlike its parent, the child is not driven by revenge. It is fascinated by the player: it follows at a distance, looks through vents, steals a keycard or evidence tag, and suddenly appears where it should not be. When frightened, it touches the player\'s suit and releases a neurological pulse, leaving the player numb for about 45 seconds. This is unsettling and dangerous, but not fatal.')
heading(doc, 'The escape', 2)
add_text(doc, 'The player must cross the ship toward command, restore enough power to launch the escape pod, and leave before the adult finds them. By the finale, the player understands the parent is not hunting for sport. It is searching for its surviving child and reacting to every source of light and movement as a threat. The final escape is bittersweet: the player leaves the child behind, alive, watching from the darkness of the command deck.')

heading(doc, '4. Continuous Level and Milestone Structure')
add_text(doc, 'The vessel is one connected spatial journey. Bulkheads, pressure doors, and restored systems pace the experience without presenting a loading screen or a level-select structure. Each milestone contains two mandatory tasks. Completing both opens the next sealed section and writes a checkpoint. On elimination, the player returns to the latest completed milestone with its critical systems still restored.')

table = doc.add_table(rows=1, cols=4); table.style = 'Table Grid'; table.alignment = WD_TABLE_ALIGNMENT.CENTER; set_fixed_width(table, [900, 2500, 3900, 2060])
headers = ['No.', 'Milestone', 'Two mandatory tasks', 'Checkpoint result']
for cell, text in zip(table.rows[0].cells, headers):
    set_cell_shading(cell, NAVY); set_cell_margins(cell); cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    r = cell.paragraphs[0].add_run(text); font(r, 9.5, 'FFFFFF', bold=True)
set_repeat_table_header(table.rows[0])
rows = [
    ('01','Sample Laboratory','Recover the specimen log; purge the damaged incubator.','Lab airlock secured.'),
    ('02','Medical and Habitation Spine','Restart the medical relay; retrieve the captain\'s command card.','Crew spine accessible.'),
    ('03','Engineering Truss','Release the cargo clamp; prime auxiliary power.','Engineering systems stable.'),
    ('04','Navigation Approach','Calibrate the star tracker; download the escape vector.','Command route unlocked.'),
    ('05','Command Center','Restore main power; arm the escape pod.','Final escape sequence begins.'),
]
for n, milestone, tasks, result in rows:
    cells = table.add_row().cells
    for cell, text in zip(cells, [n,milestone,tasks,result]):
        set_cell_margins(cell); cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = cell.paragraphs[0]; p.paragraph_format.space_after = Pt(0); r=p.add_run(text); font(r, 9.5, INK, bold=(cell is cells[0]))

heading(doc, '5. The Alien System')
heading(doc, 'The child: companion, spy, and interruption', 2)
add_text(doc, 'The child is present throughout the game. It should favor anticipation over repetition: distant movement, reflections, vent sounds, missing evidence, and short visual appearances. It occasionally steals a non-critical key or evidence item and forces a small detour. Its direct attack is a neural pulse that removes control for approximately 45 seconds. During numbness, the player can still look around but cannot thrust, interact, or activate systems. The child should not be able to eliminate the player.')
heading(doc, 'The father: lethal environmental pressure', 2)
add_text(doc, 'The adult alien is an apex threat, not a frequent chase character. It patrols key ship sections and becomes more present after Engineering. It cannot reliably see the player in darkness, but a flashlight beam, loud repair action, or open powered door can give it a lead. Once it identifies the player, it advances with terrifying certainty. Contact is an elimination. This creates a simple readable rule: light reveals solutions, but light also reveals you.')

heading(doc, '6. Elimination, Recovery, and Full Reset')
add_callout(doc, 'Three recovery chances', 'The player may be eliminated three times during one run. Each elimination returns them to the last completed milestone. The fourth elimination triggers a full-game reset, returning the player to the opening laboratory with all milestone progress cleared.')
add_text(doc, 'This system makes the game tense without punishing experimentation. The HUD should show three compact recovery indicators rather than a large life bar. After every elimination, the adult becomes slightly more alert in the next attempt, while the child leaves a subtle clue or displaced object near the recovery point. The fourth defeat is presented as a mission failure: the shuttle fades back to the first laboratory scene, the specimen log is intact, and the player begins again.')

heading(doc, '7. Gameplay Loop')
add_text(doc, 'Observe the environment, identify the two tasks needed for the next bulkhead, and decide when to use light. Drift through zero gravity, conserve momentum, listen for the child, and hide from the father in unlit compartments. Complete the milestone, receive a clear checkpoint confirmation, then enter a more dangerous but more story-rich section of the same ship. The final loop ends when command power is restored and the escape pod is armed.')

heading(doc, '8. Unity 6.5 Technical Direction')
add_text(doc, 'The project should target Unity 6.5 (6000.5.4f1) and remain viable on 2015-era laptops. The build should favor modular low-poly interiors, baked lighting, short shadow distance, compressed textures, simple materials, and occlusion culling. Realtime global illumination, heavy post-processing, high-density particles, and large numbers of dynamic lights should be avoided. The single-level structure is divided into streamed or selectively activated ship sections so inactive spaces do not consume unnecessary CPU, memory, or draw calls.')
add_text(doc, 'Zero gravity is implemented as suit thrusters rather than physics-heavy floating debris. The player uses mouse look, WASD thrust, vertical thrust controls, and momentum braking. Alien behavior can remain lightweight: patrol nodes, line-of-sight checks, audio triggers, cooldowns, and event-driven appearances are enough to create tension without expensive navigation or simulation.')

heading(doc, '9. Production Recommendation')
add_text(doc, 'Build the opening laboratory and the first milestone as the vertical slice. It must prove five things: satisfying zero-G movement, readable dark-versus-light stealth, the child\'s 45-second numbness state, the father\'s lethal detection, and checkpoint recovery. Once those are enjoyable, extend the same systems through the remaining ship sections, then add modular art, sound design, scripted scares, and evidence collectibles. The strongest version of Echoes of Asterion is intimate and deliberate: one ship, one escape route, one child watching, and one parent that never forgets the light.')

doc.core_properties.title = 'Echoes of Asterion - Game Design Report'
doc.core_properties.subject = 'Single-level space-shuttle horror game concept'
doc.core_properties.author = 'Asterion Recovery Project'
doc.save(OUT)
print(OUT)
