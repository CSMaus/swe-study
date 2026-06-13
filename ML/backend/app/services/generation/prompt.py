from app.core.config import settings


def mcq_prompt(doc: str) -> str:
    gen = settings.generation
    return (
        "Generate multiple-choice interview questions from the taxonomy document below. "
        "For each subchapter leaf (a heading numbered like N.x.y.z) and its themes, create "
        f"{gen.mcq_per_leaf} accurate, non-trivial questions. Each question has a clear "
        f"stem, {gen.options_min} to {gen.options_max} options, exactly one correct "
        "option given by its index, and a short explanation. Set path to the leaf number the "
        "question covers and theme to the source theme.\n\n"
        f"DOCUMENT:\n{doc}"
    )


def open_prompt(doc: str) -> str:
    gen = settings.generation
    return (
        "Generate open-ended interview questions from the taxonomy document below. "
        "For each subchapter leaf (a heading numbered like N.x.y.z) and its themes, create "
        f"{gen.open_per_leaf} accurate, non-trivial questions. Each question has a stem, "
        "a concise reference answer, and a rubric of grading points. Set path to the leaf "
        "number the question covers and theme to the source theme.\n\n"
        f"DOCUMENT:\n{doc}"
    )
