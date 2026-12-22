"""Country versions of the home page.

The US home page (index.html) is the master. build.py copies it to /uk/, /au/
and /ca/ and swaps every block marked <!-- R:name --> ... <!-- /R:name --> for
the text below. Keep the US wording in index.html; only the other countries
live here.
"""

# code -> (path, hreflang, og locale, short label, full name)
REGIONS = {
    "us": ("/", "en-US", "en_US", "US", "United States"),
    "uk": ("/uk/", "en-GB", "en_GB", "UK", "United Kingdom"),
    "ca": ("/ca/", "en-CA", "en_CA", "CA", "Canada"),
    "au": ("/au/", "en-AU", "en_AU", "AU", "Australia"),
}


def chips(items):
    out = []
    for it in items:
        key = it.startswith("*")
        out.append(f'<li class="chip{" chip--key" if key else ""}">{it.lstrip("*")}</li>')
    return "\n              ".join(out)


def exam_rows(rows):
    html = []
    for tag, title, text, link, items in rows:
        more = f'\n              <a class="link-under exam-row__more" href="{link[0]}">{link[1]} →</a>' if link else ""
        html.append(f"""          <article class="exam-row reveal">
            <div class="exam-row__head">
              <span class="exam-row__tag">{tag}</span>
              <h3>{title}</h3>
              <p>{text}</p>{more}
            </div>
            <ul class="chips">
              {chips(items)}
            </ul>
          </article>""")
    return '        <div class="exam-table">\n' + "\n\n".join(html) + "\n        </div>"


def tabs(labels):
    ids = ["ms", "hs", "ap"]
    out = []
    for i, (name, sub) in enumerate(labels):
        sel = "true" if i == 0 else "false"
        extra = "" if i == 0 else ' tabindex="-1"'
        out.append(f'          <button role="tab" aria-selected="{sel}" aria-controls="band-{ids[i]}" id="tab-{ids[i]}" data-tab{extra}>{name} <span>{sub}</span></button>')
    return "\n".join(out)


def topics(items):
    return "".join(f"<li>{t}</li>" for t in items)


def faq(items):
    out = []
    for i, (q, a) in enumerate(items):
        op = " open" if i == 0 else ""
        out.append(f"""          <details class="reveal"{op}>
            <summary>{q}</summary>
            <p>{a}</p>
          </details>""")
    return "\n".join(out)


GUIDE_LINK = '<a class="link-under" href="/how-to-choose-best-online-math-science-tutor/">parent’s checklist</a>'
TUTORS_A = "Graduates of various Indian Institutes of Technology (IITs), Indian Institutes of Science Education and Research (IISERs) and National Institutes of Technology (NITs), and the Indian Institute of Science (IISc). Each one teaches the subject they studied in depth, and each has passed a live demo lesson with us."
SESSIONS_A = "Lessons are live and one-on-one over Zoom or Google Meet. Tutors work through problems by hand on an iPad so your child sees every step. All your child needs is a laptop or tablet with a camera and a quiet spot."
DEMO_A = "Yes. Book a demo lecture using the button on this page or on WhatsApp, and we’ll arrange a live lesson with a tutor matched to your child’s {level} and subject."
COST_A = "Plans depend on {level}, subject and how many sessions a week. Message us on WhatsApp and we’ll share current rates, along with a demo lecture so you can see the teaching first."

CONTENT = {}

# ---------------------------------------------------------------- UK
CONTENT["uk"] = dict(
    subject_word="maths",
    title="Online Maths & Science Tutors for UK Students | Bohr Academy",
    desc="Expert online maths & science tutors from India’s IITs, IISERs, NITs & IISc for UK students in Years 7–13. Live 1:1 lessons for KS3, GCSE, IGCSE and A Level maths, physics, chemistry & biology.",
    audience="UK students",
    country="United Kingdom",
    level="year group",
    ribbon="Years 7–13 · Maths &amp; Science · KS3 · GCSE · IGCSE · A Level",
    eyebrow="Online maths &amp; science tutors · Years 7–13",
    subline="Your child deserves the best tutors — in maths &amp; science, one student at a time.",
    lede="Live, one-on-one online lessons for UK secondary and sixth-form students — from expert tutors in India who studied at various <strong>IITs, IISERs, NITs and IISc</strong>, some of the world’s most selective institutes for science and engineering.",
    facts=("7–13", "Years we teach"),
    card=("A Level Physics", "s = ut + ½at²", "Year 12 · Kinematics"),
    pillar=("Built around the UK classroom", "Lessons follow what your child is actually studying — the National Curriculum, GCSE and A Level specifications from AQA, Edexcel, OCR and WJEC, and Cambridge IGCSE — and their own homework, tests and mocks."),
    subjects_h2="From KS3 maths <em>to A Level Further Maths.</em>",
    subjects_aside="Pick a stage to see what we cover. Don’t see your child’s course? If it’s maths or science in Years 7–13, ask us — we teach it.",
    tabs=[("Key Stage 3", "Years 7–9"), ("GCSE", "Years 10–11"), ("A Level", "Years 12–13")],
    bands=[
        (["Number &amp; place value", "Fractions, decimals &amp; percentages", "Ratio &amp; proportion", "Algebra &amp; equations", "Geometry &amp; measures", "Probability &amp; statistics"],
         ["Particles &amp; the states of matter", "Forces &amp; motion", "Energy, electricity &amp; magnetism", "Cells, organisms &amp; ecosystems", "Chemical reactions", "Working scientifically"]),
        (["GCSE Maths — Foundation &amp; Higher", "Algebra &amp; quadratics", "Geometry, trigonometry &amp; vectors", "Ratio, proportion &amp; rates of change", "Probability &amp; statistics", "Level 2 Further Maths"],
         ["Combined Science (Trilogy &amp; Synergy)", "Separate Biology, Chemistry &amp; Physics", "Required practicals", "Maths skills in science", "6-mark questions &amp; exam technique"]),
        (["A Level Maths — pure, statistics &amp; mechanics", "A Level Further Maths", "AS Level Maths", "Cambridge International A Level", "MAT, TMUA &amp; STEP preparation"],
         ["A Level Physics", "A Level Chemistry", "A Level Biology", "Required practicals &amp; CPAC", "PAT &amp; ESAT preparation"]),
    ],
    explore=[("/ib-igcse-a-level-tutor/", "IB, IGCSE &amp; A Level tutor"), ("/how-to-choose-best-online-math-science-tutor/", "How to choose an online tutor")],
    exams=[
        ("GCSE", "GCSE &amp; IGCSE", "Specification-mapped lessons and past-paper practice for every major board.", ("/ib-igcse-a-level-tutor/", "IGCSE &amp; A Level tutoring"),
         ["*GCSE Maths (Foundation &amp; Higher)", "*GCSE Combined Science", "GCSE Biology · Chemistry · Physics", "Level 2 Further Maths", "*Cambridge IGCSE Maths &amp; Sciences", "Edexcel International GCSE"]),
        ("A Level", "A Level &amp; AS Level", "Two-year course support, mock exams and past-paper practice.", ("/ib-igcse-a-level-tutor/", "A Level tutoring"),
         ["*A Level Maths", "*A Level Further Maths", "*A Level Physics", "A Level Chemistry", "A Level Biology", "AS Level", "Cambridge International AS &amp; A Level"]),
        ("Boards", "Every major exam board", "We teach to your child’s exact specification and mark scheme.", None,
         ["*AQA", "*Pearson Edexcel", "*OCR", "WJEC / Eduqas", "Cambridge (CAIE)", "Scottish National 5 &amp; Higher"]),
        ("Entrance", "Entrance &amp; admissions tests", "From 13+ entrance exams to Oxbridge and university admissions tests.", None,
         ["13+ Common Entrance (maths &amp; science)", "*MAT", "*TMUA", "STEP", "PAT", "ESAT"]),
        ("Stretch", "Competitions &amp; olympiads", "For students who want harder problems than school gives them.", None,
         ["*UKMT Junior, Intermediate &amp; Senior Challenge", "British Mathematical Olympiad", "British Physics Olympiad", "UK Chemistry Olympiad", "British Biology Olympiad"]),
    ],
    exams_note="Maths and science only — we don’t teach English or other subjects.",
    session_tz=("Scheduled in UK time", "Sessions fit around school — after-school, evening and weekend slots in UK time (GMT and BST)."),
    bar_curriculum="Trained in UK exam specifications, mark schemes and exam technique",
    faq=[
        ("Which year groups and subjects do you teach?", "Years 7 to 13, and only maths and science: KS3 maths and science, GCSE and IGCSE maths and sciences, and A Level Maths, Further Maths, Physics, Chemistry and Biology."),
        ("Who are the tutors?", TUTORS_A),
        ("Are your tutors based in India? Will that work for a UK student?", "Yes, our tutors teach online from India, and they teach UK students: lessons follow your child’s exam board specification (AQA, Edexcel, OCR, WJEC or Cambridge), are in clear English, and are scheduled in UK time."),
        ("What makes a great online maths or science tutor?", f"Deep subject expertise, live one-on-one teaching, lessons that follow your child’s own course, regular updates for parents, and a demo lesson before you commit. Our {GUIDE_LINK} walks through each point."),
        ("Do you prepare students for GCSE, IGCSE and A Level exams?", "Yes — for maths and the sciences. That includes GCSE Maths (Foundation and Higher), Combined and separate sciences, Level 2 Further Maths, Cambridge and Edexcel International GCSE, A Level and AS Maths, Further Maths, Physics, Chemistry and Biology, plus admissions tests such as MAT, TMUA, PAT and STEP, and UKMT challenges."),
        ("How do online sessions work?", SESSIONS_A),
        ("Will the timings work for us in the UK?", "Yes. We schedule in UK time, around the school day, including evenings and weekends."),
        ("Do you follow my child’s exam board?", "Yes. We work from your child’s own course: their exam board specification, textbook, homework, mock exams and past papers."),
        ("Can my child try a demo lecture first?", DEMO_A.format(level="year group")),
        ("How much does it cost?", COST_A.format(level="year group")),
    ],
    footer_tag="Live one-on-one online maths &amp; science tutoring for UK students in Years 7–13, by tutors from IITs, IISERs, NITs and IISc.",
    footer_meta="Years 7–13 · Online",
    knows=["GCSE Maths", "GCSE Science", "IGCSE", "A Level Maths", "A Level Further Maths", "A Level Physics", "A Level Chemistry", "A Level Biology"],
)

# ---------------------------------------------------------------- Australia
CONTENT["au"] = dict(
    subject_word="maths",
    title="Online Maths & Science Tutors for Australian Students | Bohr Academy",
    desc="Expert online maths & science tutors from India’s IITs, IISERs, NITs & IISc for Australian students in Years 7–12. Live 1:1 lessons for NAPLAN, HSC, VCE, QCE, WACE & IB maths and science.",
    audience="Australian students",
    country="Australia",
    level="year level",
    ribbon="Years 7–12 · Maths &amp; Science · NAPLAN · HSC · VCE · QCE · ATAR",
    eyebrow="Online maths &amp; science tutors · Years 7–12",
    subline="Your child deserves the best tutors — in maths &amp; science, one student at a time.",
    lede="Live, one-on-one online lessons for Australian high school students — from expert tutors in India who studied at various <strong>IITs, IISERs, NITs and IISc</strong>, some of the world’s most selective institutes for science and engineering.",
    facts=("7–12", "Years we teach"),
    card=("HSC Physics", "s = ut + ½at²", "Year 11 · Kinematics"),
    pillar=("Built around the Australian classroom", "Lessons follow what your child is actually studying — the Australian Curriculum and your state’s senior course (HSC, VCE, QCE, WACE or SACE) — and their own homework, assessment tasks and exams."),
    subjects_h2="From Year 7 maths <em>to Specialist and Extension 2.</em>",
    subjects_aside="Pick a stage to see what we cover. Don’t see your child’s course? If it’s maths or science in Years 7–12, ask us — we teach it.",
    tabs=[("Junior secondary", "Years 7–8"), ("Middle years", "Years 9–10"), ("Senior", "Years 11–12")],
    bands=[
        (["Integers, fractions &amp; decimals", "Ratios, rates &amp; percentages", "Algebra &amp; linear equations", "Measurement &amp; geometry", "Statistics &amp; probability", "NAPLAN numeracy"],
         ["Chemical sciences", "Physical sciences — forces &amp; energy", "Biological sciences — cells &amp; ecosystems", "Earth &amp; space sciences", "Science inquiry skills"]),
        (["Linear &amp; non-linear relationships", "Pythagoras &amp; trigonometry", "Indices &amp; surds", "Quadratics", "Probability &amp; statistics", "Extension maths (10A / Stage 5 Path)"],
         ["Genetics &amp; evolution", "Atoms &amp; chemical reactions", "Motion, energy &amp; waves", "Earth &amp; space", "Research &amp; investigation skills"]),
        (["Mathematics Standard &amp; General", "Mathematics Advanced &amp; Methods", "Extension 1 &amp; Extension 2", "Specialist Mathematics", "IB Math AA / AI"],
         ["Physics", "Chemistry", "Biology", "Depth studies &amp; practical investigations", "IB Physics · Chemistry · Biology"]),
    ],
    explore=[("/ib-igcse-a-level-tutor/", "IB tutor"), ("/how-to-choose-best-online-math-science-tutor/", "How to choose an online tutor")],
    exams=[
        ("NSW", "HSC — New South Wales", "Syllabus-mapped lessons, past HSC papers and trial exam preparation.", None,
         ["*Mathematics Standard", "*Mathematics Advanced", "*Mathematics Extension 1", "Mathematics Extension 2", "*HSC Physics", "HSC Chemistry", "HSC Biology"]),
        ("VIC", "VCE — Victoria", "Study-design aligned lessons, SACs and end-of-year exam preparation.", None,
         ["General Mathematics", "*Mathematical Methods", "*Specialist Mathematics", "*VCE Physics", "VCE Chemistry", "VCE Biology"]),
        ("QLD · WA · SA", "QCE, WACE &amp; SACE", "Senior maths and science for Queensland, Western Australia and South Australia.", None,
         ["*QCE Mathematical Methods", "QCE Specialist Mathematics", "*WACE Mathematics Methods", "WACE Mathematics Specialist", "SACE Mathematical Methods", "Senior Physics · Chemistry · Biology"]),
        ("School", "NAPLAN, ATAR &amp; school assessments", "Staying ahead in class, from topic tests to the ATAR.", None,
         ["*NAPLAN Numeracy (Years 7 &amp; 9)", "Assessment tasks &amp; assignments", "Topic tests &amp; exams", "*ATAR preparation", "Selective entry &amp; scholarship tests (maths)"]),
        ("Intl", "International Baccalaureate", "For IB schools: MYP and Diploma maths and sciences.", ("/ib-igcse-a-level-tutor/", "IB tutoring"),
         ["*IB Math AA / AI (SL &amp; HL)", "IB Physics · Chemistry · Biology", "IB MYP Maths &amp; Sciences"]),
        ("Stretch", "Competitions &amp; olympiads", "For students who want harder problems than school gives them.", None,
         ["*Australian Mathematics Competition", "Australian Mathematical Olympiad program", "Australian Science Olympiads", "ICAS Maths &amp; Science"]),
    ],
    exams_note="Maths and science only — we don’t teach English or other subjects.",
    session_tz=("Easy time difference", "India is only 2½ to 5½ hours behind Australia, so after-school and evening slots fit comfortably — from Perth to Sydney — plus weekends."),
    bar_curriculum="Trained in Australian syllabuses, marking guidelines and exam formats",
    faq=[
        ("Which year levels and subjects do you teach?", "Years 7 to 12, and only maths and science: junior and middle-years maths and science, plus senior Mathematics (Standard, General, Advanced, Methods, Specialist and Extension courses), Physics, Chemistry and Biology."),
        ("Who are the tutors?", TUTORS_A),
        ("Are your tutors based in India? Will that work for an Australian student?", "Yes, our tutors teach online from India, and they teach Australian students: lessons follow your child’s state course (HSC, VCE, QCE, WACE or SACE) and the Australian Curriculum, are in clear English, and are scheduled in your Australian time zone."),
        ("What makes a great online maths or science tutor?", f"Deep subject expertise, live one-on-one teaching, lessons that follow your child’s own course, regular updates for parents, and a demo lesson before you commit. Our {GUIDE_LINK} walks through each point."),
        ("Do you prepare students for NAPLAN, the HSC, VCE and QCE?", "Yes — for maths and the sciences. That includes NAPLAN Numeracy, HSC Mathematics (Standard, Advanced, Extension 1 and 2), VCE General Mathematics, Mathematical Methods and Specialist Mathematics, QCE, WACE and SACE maths and sciences, senior Physics, Chemistry and Biology, the IB Diploma, and competitions like the Australian Mathematics Competition."),
        ("How do online sessions work?", SESSIONS_A),
        ("Will the timings work for us in Australia?", "Yes. India is only 2½ to 5½ hours behind Australian time, so after-school and evening lessons fit comfortably, along with weekends."),
        ("Do you follow my child’s state syllabus?", "Yes. We work from your child’s own course: their state syllabus or study design, textbook, homework, assessment tasks and past exam papers."),
        ("Can my child try a demo lecture first?", DEMO_A.format(level="year level")),
        ("How much does it cost?", COST_A.format(level="year level")),
    ],
    footer_tag="Live one-on-one online maths &amp; science tutoring for Australian students in Years 7–12, by tutors from IITs, IISERs, NITs and IISc.",
    footer_meta="Years 7–12 · Online",
    knows=["NAPLAN Numeracy", "HSC Mathematics", "VCE Mathematical Methods", "VCE Specialist Mathematics", "QCE Mathematics", "HSC Physics", "HSC Chemistry"],
)

# ---------------------------------------------------------------- Canada
CONTENT["ca"] = dict(
    subject_word="math",
    title="Online Math & Science Tutors for Canadian Students | Bohr Academy",
    desc="Expert online math & science tutors from India’s IITs, IISERs, NITs & IISc for Canadian students in grades 6–12. Live 1:1 lessons following Ontario, BC and Alberta curricula, plus AP, IB and SAT.",
    audience="Canadian students",
    country="Canada",
    level="grade",
    ribbon="Grades 6–12 · Math &amp; Science · Ontario · BC · Alberta · AP · IB",
    eyebrow="Online math &amp; science tutors · Grades 6–12",
    subline="Your child deserves the best tutors — in math &amp; science, one student at a time.",
    lede="Live, one-on-one online lessons for Canadian middle and high school students — from expert tutors in India who studied at various <strong>IITs, IISERs, NITs and IISc</strong>, some of the world’s most selective institutes for science and engineering.",
    facts=("6–12", "Grades we teach"),
    card=("Grade 12 Physics", "Δd = v₁Δt + ½aΔt²", "SPH4U · Kinematics"),
    pillar=("Built around the Canadian classroom", "Lessons follow what your child is actually studying — the Ontario, British Columbia, Alberta and other provincial curricula, plus AP and IB — and their own homework, tests and units."),
    subjects_h2="From grade 6 math <em>to Calculus &amp; Vectors.</em>",
    subjects_aside="Pick a grade band to see what we cover. Don’t see your child’s course? If it’s math or science in grades 6–12, ask us — we teach it.",
    tabs=[("Middle school", "Grades 6–8"), ("High school", "Grades 9–10"), ("Senior", "Grades 11–12")],
    bands=[
        (["Number sense &amp; fractions", "Ratios, rates &amp; percent", "Patterning &amp; algebra", "Geometry &amp; measurement", "Data management &amp; probability", "Financial literacy"],
         ["Matter &amp; energy", "Structures &amp; mechanisms", "Life systems", "Earth &amp; space systems", "Scientific inquiry"]),
        (["Grade 9 Math (MTH1W)", "Grade 10 Math (MPM2D)", "Math 10 (BC) · Math 10C (Alberta)", "Linear relations &amp; systems", "Quadratics &amp; trigonometry"],
         ["Grade 9 &amp; 10 Science", "Chemistry — atoms &amp; reactions", "Physics — motion, electricity &amp; light", "Biology — cells &amp; systems", "Science 10 (BC &amp; Alberta)"]),
        (["Functions (MCR3U) · Advanced Functions (MHF4U)", "Calculus &amp; Vectors (MCV4U)", "Pre-Calculus 11 &amp; 12 (BC)", "Math 30-1 &amp; Math 31 (Alberta)", "AP Calculus · IB Math"],
         ["Physics (SPH3U / SPH4U)", "Chemistry (SCH3U / SCH4U)", "Biology (SBI3U / SBI4U)", "Physics 30 · Chemistry 30 · Biology 30 (Alberta)", "AP &amp; IB sciences"]),
    ],
    explore=[("/ap-tutor/", "AP tutor"), ("/ib-igcse-a-level-tutor/", "IB tutor"), ("/sat-act-math-science-tutor/", "SAT &amp; ACT tutor"), ("/how-to-choose-best-online-math-science-tutor/", "How to choose an online tutor")],
    exams=[
        ("Province", "Provincial courses &amp; exams", "Course-by-course support, unit tests and final exam preparation.", None,
         ["*Ontario MHF4U · MCV4U", "*Ontario SPH4U · SCH4U · SBI4U", "*Alberta Diploma Exams (Math 30-1, Physics 30, Chemistry 30)", "BC Pre-Calculus 12 · Physics 12 · Chemistry 12", "BC Graduation Numeracy Assessment", "EQAO Grade 9 Math"]),
        ("AP", "Advanced Placement (AP)", "Year-long course support and May exam prep, including free-response practice.", ("/ap-tutor/", "AP tutoring"),
         ["*AP Calculus AB", "*AP Calculus BC", "AP Statistics", "*AP Physics 1", "AP Physics C", "*AP Chemistry", "AP Biology"]),
        ("IB", "International Baccalaureate", "For IB schools: MYP and Diploma math and sciences.", ("/ib-igcse-a-level-tutor/", "IB tutoring"),
         ["IB MYP Math &amp; Sciences", "*IB Math AA / AI (SL &amp; HL)", "IB Physics · Chemistry · Biology"]),
        ("Admissions", "SAT &amp; ACT", "For students applying to US universities.", ("/sat-act-math-science-tutor/", "SAT &amp; ACT tutoring"),
         ["*SAT Math", "ACT Math", "ACT Science"]),
        ("Stretch", "Contests &amp; olympiads", "For students who want harder problems than school gives them.", None,
         ["*Waterloo CEMC — Gauss, Pascal, Cayley, Fermat", "*Euclid Mathematics Contest", "Canadian Open Mathematics Challenge", "Canadian Mathematical Olympiad", "Sir Isaac Newton Exam (Physics)", "Avogadro Exam (Chemistry)"]),
    ],
    exams_note="Math and science only — we don’t teach English, French or other subjects.",
    session_tz=("Scheduled in your time zone", "Sessions fit around school — after-school, evening and weekend slots from Pacific to Atlantic time."),
    bar_curriculum="Trained in provincial curricula, AP and IB exam formats",
    faq=[
        ("Which grades and subjects do you teach?", "Grades 6 through 12, and only math and science: from grade 6 math to Advanced Functions, Calculus &amp; Vectors, Pre-Calculus 12 and Math 30-1; science across general science, biology, chemistry and physics, including AP and IB courses."),
        ("Who are the tutors?", TUTORS_A),
        ("Are your tutors based in India? Will that work for a Canadian student?", "Yes, our tutors teach online from India, and they teach Canadian students: lessons follow your child’s provincial curriculum (Ontario, BC, Alberta and others), are in clear English, and are scheduled in your Canadian time zone."),
        ("What makes a great online math or science tutor?", f"Deep subject expertise, live one-on-one teaching, lessons that follow your child’s own class, regular updates for parents, and a demo lesson before you commit. Our {GUIDE_LINK} walks through each point."),
        ("Do you prepare students for provincial exams, AP, IB or the SAT?", "Yes — for the math and science parts. That includes Ontario grade 11 and 12 university courses, Alberta Diploma Exams, BC’s Graduation Numeracy Assessment, every AP math and science course, IB MYP and Diploma math and sciences, SAT Math and ACT Math and Science, and Waterloo CEMC contests."),
        ("How do online sessions work?", SESSIONS_A),
        ("Will the timings work for us in Canada?", "Yes. We schedule in your local time zone — Pacific to Atlantic — around school hours, including evenings and weekends."),
        ("Do you follow my child’s school curriculum?", "Yes. We work from your child’s own class: their textbook, homework, quizzes and unit tests, aligned with your provincial curriculum and AP or IB course frameworks."),
        ("Can my child try a demo lecture first?", DEMO_A.format(level="grade")),
        ("How much does it cost?", COST_A.format(level="grade")),
    ],
    footer_tag="Live one-on-one online math &amp; science tutoring for Canadian students in grades 6–12, by tutors from IITs, IISERs, NITs and IISc.",
    footer_meta="Grades 6–12 · Online",
    knows=["Ontario Advanced Functions", "Ontario Calculus and Vectors", "Alberta Math 30-1", "BC Pre-Calculus 12", "AP Calculus", "IB Mathematics"],
)


def blocks(code):
    """Replacement HTML for each <!-- R:name --> block on the home page."""
    c = CONTENT[code]
    return {
        "ribbon": f'<span class="ribbon__right">{c["ribbon"]}</span>',
        "eyebrow": f'<p class="eyebrow reveal"><span class="eyebrow__num">§</span> {c["eyebrow"]}</p>',
        "subline": f'<p class="hero__subline reveal">{c["subline"]}</p>',
        "lede": f'<p class="lede reveal">{c["lede"]}</p>',
        "facts": f'<div><dt>{c["facts"][0]}</dt><dd>{c["facts"][1]}</dd></div>',
        "card": f'<div class="float-card__top"><i class="live"></i> In session · {c["card"][0]}</div>\n            <div class="hand">{c["card"][1]}</div>\n            <div class="float-card__meta">{c["card"][2]}</div>',
        "pillar": f'<h3>{c["pillar"][0]}</h3>\n            <p>{c["pillar"][1]}</p>',
        "subjects_head": f'<h2 class="h2 reveal">{c["subjects_h2"]}</h2>\n          <p class="section-head__aside reveal">{c["subjects_aside"]}</p>',
        "tabs": tabs(c["tabs"]),
        "ms_math": topics(c["bands"][0][0]), "ms_sci": topics(c["bands"][0][1]),
        "hs_math": topics(c["bands"][1][0]), "hs_sci": topics(c["bands"][1][1]),
        "ap_math": topics(c["bands"][2][0]), "ap_sci": topics(c["bands"][2][1]),
        "exams": exam_rows(c["exams"]),
        "exams_note": f'<p class="exams__note reveal">{c["exams_note"]}</p>',
        "session_tz": f'<h3>{c["session_tz"][0]}</h3><p>{c["session_tz"][1]}</p>',
        "bar_curriculum": f'<li><span>Curriculum</span>{c["bar_curriculum"]}</li>',
        "faq": faq(c["faq"]) + "\n        </div>",
        "exams_h2": f'<h2 class="h2 reveal">Every test that has <em>a {c["subject_word"]} or science section.</em></h2>',
    }


# Plain text swaps applied to the rest of the page (spelling, "grade" vs "year")
def swaps(code):
    c = CONTENT[code]
    out = [("your child’s grade, subject", f"your child’s {c['level']}, subject"),
           ("with their grade and subject", f"with their {c['level']} and subject"),
           ("matched to your child’s grade and subject", f"matched to your child’s {c['level']} and subject")]
    if c["subject_word"] == "maths":
        out += [("practice until it’s automatic", "practise until it’s automatic")]
    return out
