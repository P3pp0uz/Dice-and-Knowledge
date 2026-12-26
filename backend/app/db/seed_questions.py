from app.db.question_bank import QuestionBank
from app.models.game_models import Difficulty

INITIAL_QUESTIONS = [
    # EASY
    (
        "Which GoF creational pattern ensures a class has only one instance and provides a global point of access to it?",
        ["Factory Method", "Singleton", "Builder", "Prototype"],
        1,
        Difficulty.EASY,
        "Design Patterns",
        "Singleton restricts instantiation to a single shared instance.",
    ),
    (
        "Which architectural style organizes a system into horizontal layers where each layer provides services to the layer above it?",
        ["Pipe-and-Filter", "Layered Architecture", "Event-Driven", "Blackboard"],
        1,
        Difficulty.EASY,
        "Architectural Styles",
        "Layered architecture separates concerns into hierarchical tiers such as Presentation, Domain, and Persistence.",
    ),
    (
        "In software quality attributes, what does 'Modifiability' primarily measure?",
        ["Speed of response under peak load", "Ease and cost of making changes to the system", "Ability to recover from hardware faults", "Resistance to unauthorized access"],
        1,
        Difficulty.EASY,
        "Quality Attributes",
        "Modifiability evaluates how quickly and safely a system can accommodate changes.",
    ),
    (
        "Which testing level focuses on verifying individual functions, methods, or classes in isolation?",
        ["System Testing", "Acceptance Testing", "Unit Testing", "Regression Testing"],
        2,
        Difficulty.EASY,
        "Software Testing",
        "Unit testing validates the smallest testable parts of an application independently.",
    ),
    (
        "Which GoF structural pattern attaches additional responsibilities to an object dynamically without subclassing?",
        ["Decorator", "Adapter", "Flyweight", "Facade"],
        0,
        Difficulty.EASY,
        "Design Patterns",
        "Decorator wraps an object to extend its behavior dynamically at runtime.",
    ),
    (
        "Which GoF behavioral pattern defines a family of algorithms, encapsulates each one, and makes them interchangeable?",
        ["Observer", "Strategy", "Command", "Template Method"],
        1,
        Difficulty.EASY,
        "Design Patterns",
        "Strategy decouples algorithm selection from the client using it.",
    ),
    # HARD
    (
        "In a Quality Attribute Scenario (Bass et al.), which six parts define a concrete quality requirement?",
        [
            "Actor, Use Case, Precondition, Flow, Postcondition, Exception",
            "Source of Stimulus, Stimulus, Environment, Artifact, Response, Response Measure",
            "Component, Connector, Port, Role, Attachment, Constraint",
            "Context, Problem, Forces, Solution, Consequences, Related Patterns",
        ],
        1,
        Difficulty.HARD,
        "Quality Attributes",
        "Bass et al. specify quality scenarios using Source, Stimulus, Environment, Artifact, Response, and Response Measure.",
    ),
    (
        "What is the primary architectural difference between an Adapter and a Facade?",
        [
            "Adapter simplifies a whole subsystem interface; Facade converts one interface into another",
            "Adapter converts an existing interface to match what a client expects; Facade defines a unified higher-level interface for a subsystem",
            "Adapter is a behavioral pattern; Facade is a creational pattern",
            "Adapter requires multiple inheritance; Facade forbids composition",
        ],
        1,
        Difficulty.HARD,
        "Design Patterns",
        "Adapter bridges incompatible interfaces, whereas Facade provides a simplified entry point to a complex subsystem.",
    ),
    (
        "In white-box testing (Pezze & Young), which coverage criterion is strictly stronger than Statement Coverage?",
        ["Random Input Coverage", "Branch (Decision) Coverage", "Function Entry Coverage", "Smoke Coverage"],
        1,
        Difficulty.HARD,
        "Software Testing",
        "Branch coverage requires every true and false outcome of each decision to be executed, which subsumes statement coverage.",
    ),
    (
        "In formal verification of concurrent systems, what does 'Model Checking' do?",
        [
            "Executes random unit tests in production",
            "Exhaustively explores the finite state space of a system model to verify temporal logic properties",
            "Measures cyclomatic complexity of source files",
            "Translates UML class diagrams into SQL schemas",
        ],
        1,
        Difficulty.HARD,
        "Formal Methods",
        "Model checking algorithmically verifies whether a state-transition model satisfies properties expressed in temporal logic (e.g., LTL/CTL).",
    ),
    (
        "Why do Microservices architectures typically trade off strong ACID consistency for Eventual Consistency?",
        [
            "Because HTTP does not support JSON payloads",
            "To preserve service autonomy and availability across distributed databases under the CAP theorem",
            "Because relational databases cannot be containerized",
            "To eliminate the need for automated testing",
        ],
        1,
        Difficulty.HARD,
        "Architectural Styles",
        "Distributed services avoid tight two-phase commit locks to maintain loose coupling and high availability.",
    ),
    (
        "In self-adaptive software systems, what are the four phases of the MAPE-K feedback loop?",
        [
            "Monitor, Analyze, Plan, Execute over shared Knowledge",
            "Measure, Alert, Patch, Evaluate over Kernel",
            "Mock, Assert, Profile, Export over Kanban",
            "Manage, Allocate, Provision, Encrypt over Keys",
        ],
        0,
        Difficulty.HARD,
        "Adaptive Systems",
        "MAPE-K stands for Monitor, Analyze, Plan, Execute, sharing a central Knowledge base.",
    ),
]


def seed_default_questions(bank: QuestionBank) -> int:
    """Inserisce le domande base solo se il database è ancora vuoto."""
    if bank.get_question(Difficulty.EASY) is not None or bank.get_question(Difficulty.HARD) is not None:
        return 0
    count = 0
    for text, options, correct_idx, diff, topic, explanation in INITIAL_QUESTIONS:
        bank.add_question(text, options, correct_idx, diff, topic, explanation)
        count += 1
    return count
