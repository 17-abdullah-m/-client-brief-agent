"""Find the first missing client requirement or hand back a complete brief."""


def decide(d):
    for field, question in d["questions"].items():
        if not str(d["brief"].get(field, "")).strip():
            return {"ask": question, "missing_field": field}
    return {"ready_for_kickoff": d["brief"]}
