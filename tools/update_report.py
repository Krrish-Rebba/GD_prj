from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from pathlib import Path

path = Path(r"Echoes_of_Asterion_Game_Design_Report_Revised.docx")
doc = Document(path)

def replace_containing(fragment, replacement):
    for paragraph in doc.paragraphs:
        if fragment in paragraph.text:
            paragraph.clear()
            run = paragraph.add_run(replacement)
            run.font.name = 'Calibri'
            run._element.rPr.rFonts.set(qn('w:ascii'), 'Calibri')
            run._element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri')
            run.font.size = Pt(11)
            run.font.color.rgb = RGBColor(30, 41, 51)
            return
    raise RuntimeError('Missing paragraph: ' + fragment)

replace_containing('The intended feeling is tense but approachable.', 'The intended feeling is tense but approachable. Fear comes from uncertainty, sound, darkness, and the uneasy behavior of a newborn alien rather than constant combat. The player has no weapon. Their strongest tool is the suit flashlight, but light is also dangerous: the adult alien can only properly track a lit target. Darkness is therefore shelter, misdirection, and a deliberate choice. Portable lamps, emergency flares, powered panels, and other light-emitting objects can be activated or thrown to redirect the adult alien away from the player.')
replace_containing('The second egg survives and hatches into a small alien.', 'The second egg survives and hatches into a small alien. Unlike its parent, the child is not driven by revenge. It is fascinated by the player: it follows at a distance, looks through vents, steals a keycard or evidence tag, and suddenly appears where it should not be. Still learning what its body can do, it randomly releases a small radiation pulse. The pulse disrupts the player\'s nervous system and leaves them numb for about 45 seconds. This is unsettling and dangerous, but not fatal.')
replace_containing('The child is present throughout the game.', 'The child is present throughout the game. It should favor anticipation over repetition: distant movement, reflections, vent sounds, missing evidence, and short visual appearances. It occasionally steals a non-critical key or evidence item and forces a small detour. Its accidental small-scale radiation burst removes control for approximately 45 seconds. During numbness, the player can still look around but cannot thrust, interact, or activate systems. The child should not be able to eliminate the player.')
replace_containing('The adult alien is an apex threat', 'The adult alien is an anxious guardian, not a mindless apex predator. It patrols key ship sections and becomes more present after Engineering, primarily searching for its child rather than seeking combat. It cannot reliably see the player in darkness, but a flashlight beam, loud repair action, or open powered door can give it a lead. The player can activate or throw another light-emitting object to create a stronger point of interest and pull it away. Once it identifies the player directly, however, it advances with terrifying certainty. Contact is an elimination. This creates a simple readable rule: light reveals solutions, but light also reveals you.')
replace_containing('Observe the environment, identify the two tasks', 'Observe the environment, identify the two tasks needed for the next bulkhead, and decide when to use light. Drift through zero gravity, conserve momentum, listen for the child, and hide from the father in unlit compartments. Use a flare, emergency lamp, or powered object as a decoy when the adult is searching; read the warning signs of an EMP discharge; and treat the child-handover option as a last-resort escape tool. Complete the milestone, receive a clear checkpoint confirmation, then enter a more dangerous but more story-rich section of the same ship. The final loop ends when command power is restored and the escape pod is armed.')

def add_heading(text, style):
    p = doc.add_paragraph(style=style)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = 'Calibri'; r._element.rPr.rFonts.set(qn('w:ascii'), 'Calibri'); r._element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri')
    r.font.bold = True
    r.font.size = Pt(16 if style == 'Heading 1' else 13)
    r.font.color.rgb = RGBColor(46, 139, 139)

def add_body(text):
    p = doc.add_paragraph(style='Normal')
    p.paragraph_format.space_after = Pt(8); p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text); r.font.name = 'Calibri'; r._element.rPr.rFonts.set(qn('w:ascii'), 'Calibri'); r._element.rPr.rFonts.set(qn('w:hAnsi'), 'Calibri'); r.font.size = Pt(11); r.font.color.rgb = RGBColor(30, 41, 51)

add_heading('10. Updated Alien Interaction Rules', 'Heading 1')
add_heading('Light as a deliberate distraction', 'Heading 2')
add_body('Light-emitting objects are usable environmental tools. The player can power up, place, or throw emergency lamps, flares, handheld work lights, and selected ship panels to make the adult alien investigate a visible source. A decoy is temporary and should consume a limited resource or leave the player without that useful light later. This turns lighting from a simple stealth penalty into a meaningful survival choice.')
add_heading('The parent EMP event', 'Heading 2')
add_body('The adult alien can release a massive electromagnetic-radiation pulse. The EMP blocks electric signals: powered doors pause, HUD elements distort, communications disappear, electronic indicators fail, and active electric decoys shut down. The pulse is preceded by a low-frequency pressure sound, flicker, and static. This warning gives the player a short chance to drift into darkness, find cover, or rely on a non-electronic flare. The EMP is both the parent\'s overwhelming physical capability and a way to reshape a familiar room into a new threat.')
add_heading('The child and the handover choice', 'Heading 2')
add_body('The child\'s radiation is accidental, not malicious. Its small-scale bursts numb the player for around 45 seconds because it is still learning control of its body. At a few high-risk moments, the player may choose to bring or lure the child into the parent\'s view. The anxious parent immediately focuses on its child, creating a vital opening. This is a desperate bargain: once the child is handed over, the player loses the only living distraction the parent truly values. Thereafter, light sources and decoys cannot reliably pull the parent away; the player must escape quickly or face an almost certain elimination. The handover remains optional and should feel emotionally costly rather than mechanically optimal.')
doc.save(path)