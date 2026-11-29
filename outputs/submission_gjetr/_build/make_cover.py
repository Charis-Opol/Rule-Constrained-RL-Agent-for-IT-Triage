"""Write ../Cover_letter.docx.  python make_cover.py"""
import re

import docx
from docx.enum.text import WD_COLOR_INDEX
from docx.shared import Pt

P = [
    '[Date]',
    'The Editor-in-Chief\nGlobal Journal of Engineering and Technology Review',
    '**Submission: “Reinforcement Learning for IT Incident Triage and Response: A Systematic Literature Review”**',
    'Dear Editor,',
    'Please consider the enclosed manuscript for publication as a review paper.',
    '**Significance.** IT support and security teams often have to decide how to handle an incident before its cause is known: investigate further, apply a fix, or escalate it to a person. Reinforcement learning can treat this as a sequence of decisions, but the relevant work is spread across IT operations, security operations and safe reinforcement learning. Following PRISMA 2020, the review searched Scopus, IEEE Xplore and the ACM Digital Library, screened 131 records and included 34 studies. Seven studies include escalation to a person, only one combines information gathering, a response action and escalation, and only three report what happens to a blocked or uncertain decision. No study reports a single policy that learns to investigate, act or escalate for IT service incidents under explicit rules.',
    '**Originality.** The manuscript has not been published, in whole or in part, and is not under consideration by any other journal. [Confirm after any withdrawal from IEEE Access, SN Computer Science or Artificial Intelligence Review.] All authors have read the manuscript and approve its submission. [Confirm with each co-author.]',
    '**Overlap.** Parts of the Introduction and Literature Review draw on, and in places repeat wording from, the first author’s unpublished undergraduate project report (Uganda Christian University, 2026), which also summarises some findings of this review. The report has not been published or submitted to a journal.',
    '**Use of AI.** An AI assistant (Claude Opus 5.5, Anthropic) was used in conducting the review and in condensing and formatting the manuscript, as described in the Methods and the Acknowledgment. The authors are accountable for the content.',
    '**Conflicts of interest and funding.** The authors have no relevant financial or non-financial interests to disclose, and no funding was received.',
    '**Files.** Manuscript with author details, blinded manuscript, and two supplementary files in named and blinded form.',
    'Yours sincerely,',
    'Charis Opol, on behalf of Lisa Lusinga Namugenyi, Nathaniel Mugenyi Anzo, Daniel Magero Mugulo, Cole Rodney Migisha and Raymond Ian Osolo\nDepartment of Computing and Technology, Faculty of Engineering, Design and Technology, Uganda Christian University, Kampala, Mukono District, Uganda\nB29654@students.ucu.ac.ug; charisopol@gmail.com\n[Postal address and phone number]',
]
d = docx.Document()
d.styles['Normal'].font.name, d.styles['Normal'].font.size = 'Times New Roman', Pt(11)
for t in P:
    p = d.add_paragraph()
    for part in re.split(r'(\*\*.*?\*\*|\[[^\]]+\])', t):
        r = p.add_run(part.strip('*') if part.startswith('**') else part)
        r.bold = part.startswith('**')
        if part.startswith('['):
            r.font.highlight_color = WD_COLOR_INDEX.YELLOW
d.save('../Cover_letter.docx')
