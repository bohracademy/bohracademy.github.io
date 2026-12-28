"""AP subject lessons linked from the exam hub and related subject pages."""
from pages import PAGES


def course(subject, parent, title, desc, heading, lede, lesson, topics, faq, exams):
    source = next(p for p in PAGES if p["slug"] == parent)
    return dict(
        slug=f"ap-{subject.lower()}-tutor", parent=parent, nav=f"AP {subject} tutor",
        title=title, desc=desc, eyebrow="Advanced Placement · Live 1:1 exam prep",
        h1=heading, lede=lede, demo=f"AP {subject}", how="Inside <em>a lesson.</em>",
        intro=lesson, cover=topics, faq=faq, exams=exams,
        **{key: source[key] for key in ("img", "img_alt", "img_pos")},
    )


AP_COURSES = [
    course(
        "Calculus", "online-calculus-tutor",
        "Online AP Calculus AB & BC Tutor | 1:1 Exam Prep",
        "Get one-on-one AP Calculus AB or BC help with derivatives, integrals, series and free-response questions. Request a free 40-minute online demo.",
        "AP Calculus tutoring <em>for AB and BC.</em>",
        "Your child can bring a graph, an unfinished solution or a marked quiz. A calculus teacher works through the reasoning with them, from choosing a method to justifying the answer.",
        [
            "<strong>Try this AB question.</strong> A tank starts with 10 litres of water. Water flows in at 3 litres per minute and out at 1 litre per minute. After four minutes, a student writes 8 litres. Where did the other 10 go?",
            "The student found the change correctly. The net rate is 2 litres per minute, so the tank gains 8 litres and ends with 18. Next, the teacher replaces the constant rate with a graph. Your child shades the signed area and decides when to add the starting amount.",
            "<strong>For BC students</strong>, we also work on choosing convergence tests and bounding error. For example, if a student uses the alternating series error bound, they need to explain why the term magnitudes decrease to zero before using the first omitted term.",
        ],
        [
            ("AB and BC", ["Limits and continuity", "Derivatives and related rates", "Integration and accumulation", "Differential equations"]),
            ("Additional BC topics", ["Parametric and polar curves", "Vector-valued functions", "Series and convergence", "Taylor polynomials"]),
            ("Writing solutions", ["Connect a graph to a derivative", "State units in context", "Justify extrema", "Review timed responses"]),
        ],
        [
            ("Should I request an AB or BC teacher?", "Use the course name on the school schedule. Both cover derivatives and integrals. Mention BC if the class is working on topics such as infinite series or polar area."),
            ("What if algebra is slowing my child down?", "Bring a problem where the setup was right but the final answer went wrong. We isolate the algebra or trigonometry step and then return to the calculus problem."),
            ("Can we focus on free-response practice?", "Yes. Bring a recent attempt. The tutor can check the setup, calculations and written justification separately, then ask your child to solve a similar problem independently."),
        ], ["AP Calculus AB", "AP Calculus BC"],
    ),
    course(
        "Chemistry", "online-chemistry-tutor",
        "Online AP Chemistry Tutor | 1:1 Lessons & Exam Prep",
        "Practice equilibrium, kinetics, acids and bases, and lab reasoning with a one-on-one AP Chemistry tutor. Request a free 40-minute online demo lesson.",
        "AP Chemistry tutoring <em>one-on-one.</em>",
        "Work with a chemistry teacher who can connect a particle diagram to an equation and help your child put that reasoning into words on the AP exam.",
        [
            "<strong>What happens when a solution is diluted?</strong> A student adds water to 25.0 mL of a 0.20 M sodium chloride solution until the total volume reaches 100.0 mL. Ask them to sketch the dissolved ions before they touch a calculator.",
            "The same number of sodium and chloride ions now occupies four times the volume. The concentration falls to one quarter of its original value, 0.050 M. The tutor checks the calculation by asking what stayed constant and what changed.",
            "Then we change the question. What if the final volume went slightly above the mark on the flask? Your child explains why the measured concentration would be lower than intended. That last step connects a calculation to experimental error.",
        ],
        [
            ("Particles and reactions", ["Atomic structure and bonding", "Intermolecular forces", "Stoichiometry and solutions", "Net ionic equations"]),
            ("Rates and energy", ["Rate laws and mechanisms", "Thermochemistry", "Equilibrium and buffers", "Electrochemistry"]),
            ("Lab and exam skills", ["Titration curves", "Particle diagrams", "Sources of error", "Free-response explanations"]),
        ],
        [
            ("Can a lesson focus entirely on acids and bases?", "Yes. Bring a titration curve or a buffer question. The teacher can help your child identify the species present at each stage before choosing a calculation."),
            ("How do you approach AP Chemistry lab questions?", "We use data and diagrams to discuss controls, measurements and sources of uncertainty. Your child practices explaining how a particular error affects a result."),
            ("What should we bring to the demo?", "One problem with the student’s own working is useful. A topic such as equilibrium or reaction rates is enough if there is no recent quiz."),
        ], ["AP Chemistry", "Multiple-choice practice", "Free-response practice"],
    ),
    course(
        "Physics", "online-physics-tutor",
        "AP Physics 1, 2 & C Tutors Online | 1:1 Exam Prep",
        "Choose AP Physics 1, 2, C Mechanics or C Electricity and Magnetism. Work on diagrams, derivations and experiments with a private online physics tutor.",
        "Online AP Physics tutors <em>for 1, 2 and C.</em>",
        "Tell us which AP Physics course your child takes. We match the math in each lesson to the class, from algebra-based models to calculus-based derivations.",
        [
            "<strong>At the top of a ball’s flight, what is zero?</strong> A student may draw no forces because a ball thrown straight up stops for an instant. The tutor asks them to draw the ball just before, at and just after the highest point.",
            "Ignoring air resistance, the force of gravity points down in all three drawings. The velocity is zero at the top, but the acceleration is still about 9.8 m/s² downward. In Physics 1, a velocity–time graph makes the difference visible.",
            "In Physics C: Mechanics, your child can use the same graph to explain how the derivative of velocity can be negative even when velocity is zero. For Electricity and Magnetism, we can apply the graph-reading skill to the relationship between electric potential and field.",
        ],
        [
            ("Physics 1", ["Free-body diagrams", "Energy and momentum", "Rotation and oscillations", "Fluids"]),
            ("Physics 2", ["Thermodynamics", "Electricity and magnetism", "Waves and optics", "Modern physics"]),
            ("Physics C", ["Mechanics with calculus", "Electric fields and potential", "Circuits and induction", "Deriving symbolic results"]),
        ],
        [
            ("What is the difference between Physics 1, 2 and C?", "Physics 1 and 2 use algebra. Physics C uses calculus and has separate Mechanics and Electricity and Magnetism exams. Send the exact course name when requesting a demo."),
            ("Can a tutor help with experimental design?", "Yes. We ask what to measure, which variables to hold fixed and what a graph’s slope or intercept would tell us about the system."),
            ("My child knows the formulas but cannot start a problem. What helps?", "We begin by defining the system, drawing a diagram and predicting a direction or trend. Only then do we choose an equation and check the units."),
        ], ["AP Physics 1", "AP Physics 2", "AP Physics C: Mechanics", "AP Physics C: Electricity and Magnetism"],
    ),
    course(
        "Biology", "online-biology-tutor",
        "Online AP Biology Tutor | 1:1 Lessons & Exam Prep",
        "Get help with AP Biology data analysis, genetics, cellular processes and written explanations. Try a free 40-minute lesson with a biology tutor online.",
        "AP Biology tutoring <em>with live feedback.</em>",
        "Your child may remember the vocabulary and still struggle to explain a new experiment. A biology tutor helps them build an answer from the data in front of them.",
        [
            "<strong>Can an enzyme experiment tell us why a reaction slowed down?</strong> In a model experiment, the same amount of enzyme produces 12 units of product per minute at 35 °C and 3 at 65 °C. A student writes that the enzyme denatured.",
            "First we separate the observation from the explanation. The rate fell by 75%. A change in the shape of the active site could explain the drop, but the rates alone cannot establish what happened to the protein.",
            "The teacher asks what evidence would help. One option is to cool the heated enzyme back to 35 °C and compare its activity with an unheated control at the same temperature, using fresh substrate. Your child predicts the result and explains what each outcome would mean.",
        ],
        [
            ("Cells and energy", ["Membrane transport", "Enzymes and metabolism", "Photosynthesis and respiration", "Cell communication"]),
            ("Genes and populations", ["Heredity and probability", "Gene expression", "Natural selection", "Ecology"]),
            ("Scientific reasoning", ["Read unfamiliar figures", "Identify controls", "Calculate percent change", "Defend a claim with data"]),
        ],
        [
            ("Can we work on genetics problems?", "Yes. A lesson might start with a pedigree, use it to rule out inheritance patterns and then calculate the probability of a particular outcome."),
            ("How do you help with long AP Biology responses?", "We mark the task in each part, such as describe, predict or justify. Your child chooses a piece of evidence and connects it to a biological mechanism."),
            ("What if my child is overwhelmed by terminology?", "We start with a process they can draw, such as transport across a membrane. We add terms as they become useful and ask the student to explain the diagram without notes."),
        ], ["AP Biology", "Data analysis", "Free-response practice"],
    ),
    course(
        "Statistics", "online-math-tutor",
        "Online AP Statistics Tutor | 1:1 Exam Prep & Practice",
        "Learn to choose a statistical method, interpret results and explain conclusions with a private online AP Statistics teacher. Request a free demo lesson.",
        "AP Statistics tutoring <em>one-on-one.</em>",
        "A calculator can produce a result in seconds. We help students decide which method fits the question and explain what the result means in plain English.",
        [
            "<strong>Does a larger sample fix a biased survey?</strong> A school asks 200 students at basketball practice whether it should extend gym hours. Of those, 160 say yes. Can the school conclude that 80% of all students want longer hours?",
            "The percentage is correct for the students who answered. The difficulty is who had a chance to respond. Students who use the gym may be more likely to want it open longer. Interviewing another 200 players would leave the same concern.",
            "We ask your child to redesign the survey using a random sample from the school register. Then we discuss whether sampling separately within each grade might help and how to account for different grade sizes.",
        ],
        [
            ("Collecting data", ["Sampling and bias", "Random assignment", "Observational studies", "Designing comparisons"]),
            ("Exploring patterns", ["Distributions and outliers", "Regression and residuals", "Probability", "Simulation"]),
            ("Statistical inference", ["Check assumptions", "Confidence intervals", "Significance tests", "Conclusions in context"]),
        ],
        [
            ("Can my child practice choosing a test?", "Yes. We begin with the question, the type of variable and whether the observations are paired or independent. Your child explains the choice before doing calculations."),
            ("Do you help with interpreting calculator output?", "Yes. Bring the output and original question. We connect each relevant number to the population, parameter and claim in the problem."),
            ("How can we prepare for written responses?", "Try explaining a confidence interval in one sentence that names the population, parameter and units. A tutor can check the wording and ask what the interval still leaves uncertain."),
        ], ["AP Statistics", "Study design", "Statistical reasoning"],
    ),
]
