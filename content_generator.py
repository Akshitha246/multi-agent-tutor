knowledge_base = {
    "AI": {
        1: "Artificial Intelligence simulates human intelligence.",
        2: "Machine Learning allows systems to learn from data.",
        3: "Deep Learning uses multi-layer neural networks."
    },
    "Math": {
        1: "Algebra deals with equations.",
        2: "Calculus studies change.",
        3: "Linear algebra focuses on vectors."
    }
}

def generate_content(subject, difficulty):
    explanation = knowledge_base[subject][difficulty]

    quiz = [
        "What is the main concept?",
        "Define it in simple terms.",
        "Give one example.",
        "Why is it important?",
        "Where is it applied?",
        "What are limitations?",
        "Compare with related topic."
    ]

    print("\n📖 Explanation:")
    print(explanation)

    print("\n📝 Quiz:")
    for i, q in enumerate(quiz):
        print(f"{i+1}. {q}")