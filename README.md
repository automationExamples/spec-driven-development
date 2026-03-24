Here is the updated, professionally formatted `CODEGEN.md` file. It incorporates the specific technical hurdles you overcame (like the FastAPI 204 error) and the high-level strategy you used to accelerate the frontend development.

---

# 🤖 Codegen Strategy & Tooling

This project leverages modern LLMs (Gemini 1.5 Pro / Claude 3.5 Sonnet) within a **Spec-Driven Development (SDD)** framework to ensure high architectural fidelity and rapid delivery.

## 1. Spec-to-Plan Transformation

Rather than requesting generic implementations, I utilized **Context-Injected Prompting**. By providing the raw Markdown from the `SPECS/` directory, I ensured the AI acted as a Senior Architect constrained by project-specific rules.

**Example Prompt Pattern:**

> "Act as a Senior Architect. Based on `SPECS/task-filtering.md`, generate a Technical Plan and the necessary Pydantic models. Ensure the status field uses a Python Enum for automatic 422 error handling as required by the spec."

## 2. Test-Driven Scaffolding

To ensure engineering quality, the Test Suite was generated simultaneously with the implementation.

- **Acceleration:** By feeding the AI the `task-crud.md` acceptance criteria, I generated a `pytest` suite covering 12+ criteria in seconds.
- **Protocol Validation:** Used the tool to identify and resolve a FastAPI `AssertionError` regarding the **HTTP 204 No Content** standard, ensuring the API strictly follows REST protocols.
- **Test-Driven UI Validation:** To ensure the React frontend strictly adhered to the `task-ui.md` spec, I used the AI to generate unit tests targeting the "Status State Machine." This allowed me to verify that clicking the "Start →" button correctly triggered a transition to `in_progress` before even launching the browser, ensuring a bug-free manual smoke test.

## 3. Solving the "Context Gap" (Type Parity)

When transitioning between the backend (Python) and frontend (TypeScript), I used the AI to maintain strict **Type Parity**. I provided the Python `models.py` and requested the equivalent TypeScript interfaces (`types/task.ts`), eliminating manual mapping errors and ensuring the frontend and backend were perfectly synced.

## 4. Iterative Refinement (The "Spec Loop")

In alignment with the project's `RULES.md`, logic errors were addressed by returning to the "Source of Truth." When a requirement for field immutability was identified:

1.  The `SPECS/` were verified.
2.  The AI was prompted: _"Refer back to SPECS/task-crud.md Requirement #3. Rewrite the storage.py update method to exclude created_at from the payload."_
3.  This process ensured that the documentation and implementation never drifted apart.

---

### Final Submission Checklist:

- [x] **Backend:** 31/31 Tests Passed.
- [x] **Frontend:** 3/3 Component Tests Passed.
- [x] **Docs:** `CODEGEN.md`, `SETUP.md`, and all `SPECS/*.md` files present.
