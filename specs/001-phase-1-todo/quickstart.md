# Quickstart Guide: Phase I In-Memory Todo Application

**Created**: 2026-01-10
**Purpose**: Get the Phase I console application up and running quickly

## Prerequisites

- **Python 3.13+** installed
- **UV** package manager installed
- Git (for cloning repository)
- Command-line terminal

---

## Installation (2 minutes)

### 1. Clone Repository

```bash
git clone <repository-url>
cd phase-1-edited
```

### 2. Install Dependencies with UV

```bash
uv sync
```

This command:
- Creates a virtual environment (if needed)
- Installs all project dependencies
- Ensures reproducible dependency versions

### 3. Verify Installation

```bash
python --version  # Should show Python 3.13+
uv --version      # Should show UV version
```

---

## Running the Application

### Start the Todo Console

```bash
python -m todo.cli
```

This launches the interactive console application.

---

## First-Time Usage (5 minutes)

### 1. Create Your First Task

When you see the menu, type:

```
> add
```

Then provide task details:
```
Title: Buy groceries
Description (optional): Milk, eggs, bread
```

**Result**: Task created with ID 1, displayed as incomplete.

### 2. View Your Tasks

```
> list
```

**Output**:
```
Tasks:
  [1] Buy groceries
      Milk, eggs, bread
      Status: Incomplete
```

### 3. Complete a Task

```
> complete
Task ID: 1
```

**Result**: Task 1 marked as complete.

### 4. Verify Completion

```
> list
```

**Output**:
```
Tasks:
  [1] Buy groceries
      Milk, eggs, bread
      Status: Complete
```

### 5. Add Another Task

```
> add
Title: Pay bills
Description: Rent, electricity, internet
```

### 6. Update a Task

```
> update
Task ID: 2
New title (press Enter to skip): Pay monthly bills
New description (press Enter to skip):
```

**Result**: Task 2 title updated.

### 7. Delete a Task

```
> delete
Task ID: 1
```

**Result**: Task 1 removed from the list.

### 8. Exit the Application

```
> exit
```

or press `Ctrl+C` to quit.

---

## Command Reference

### Available Commands

| Command | Description | Required Input |
|---------|-------------|-----------------|
| `add` | Create a new task | Title (required), Description (optional) |
| `list` | View all tasks | None |
| `update` | Update task title/description | Task ID, New title (optional), New description (optional) |
| `delete` | Delete a task | Task ID |
| `complete` | Toggle task completion status | Task ID |
| `help` | Show command reference | None |
| `exit` | Quit application | None |

---

## Common Workflows

### Workflow 1: Capture Ideas Quickly

```
> add
Title: Email manager about project
Description:

> add
Title: Schedule team meeting
Description: Discuss sprint planning
```

### Workflow 2: Work Through Tasks

```
> list

> complete
Task ID: 2

> list

> complete
Task ID: 1
```

### Workflow 3: Clean Up Completed Tasks

```
> list

> delete
Task ID: 1

> delete
Task ID: 2
```

---

## Error Handling

### Task Not Found

```
> update
Task ID: 999
New title (press Enter to skip): Test title

Error: Task with ID 999 not found
Hint: Use 'list' to see available tasks
```

### Empty Title

```
> add
Title:

Error: Title cannot be empty
```

### Invalid Command

```
> foobar
Error: Unknown command: foobar
Hint: Use 'help' to see available commands
```

---

## Keyboard Shortcuts

- `Enter`: Submit input
- `Ctrl+C`: Exit application immediately
- Arrow keys: Navigate command history (if supported by terminal)

---

## Session Behavior

### What Happens on Exit?

- **All tasks are lost** - Data is stored in memory only for Phase I
- No files or database are created/modified
- Application state resets to empty on next run

### Why In-Memory Only?

Phase I is an educational prototype focused on:
- Clean architecture principles
- Domain layer design
- Future phase evolution readiness

Future phases will add:
- **Phase II**: Persistent storage with database
- **Phase V**: Cloud deployment with distributed state

---

## Troubleshooting

### Application Won't Start

**Issue**: `python -m todo.cli` fails

**Solutions**:
1. Ensure you're in the project root directory
2. Check Python version: `python --version` (must be 3.13+)
3. Run `uv sync` to ensure dependencies installed
4. Check that `src/` directory exists

### Module Not Found Error

**Issue**: `ModuleNotFoundError: No module named 'todo'`

**Solution**: Ensure `PYTHONPATH` includes project root:
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python -m todo.cli
```

### UV Not Working

**Issue**: `uv: command not found`

**Solution**: Install UV:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## Next Steps

1. **Explore Layered Architecture**:
   - Read `specs/001-phase-1-todo/plan.md` for design overview
   - Review `src/domain/` for business logic
   - Examine `src/application/` for use cases
   - Check `src/interfaces/` for CLI adapter

2. **Understand Future Evolution**:
   - Phase II: See how services become REST endpoints
   - Phase III: See how services become MCP tools
   - Phase V: See how repository evolves to PostgreSQL

3. **Run Tests**:
   ```bash
   uv run pytest tests/
   ```

4. **Read Source Code**:
   - Start with `src/domain/models.py` (Task entity)
   - Review `src/application/services.py` (business operations)
   - Examine `src/interfaces/cli.py` (console interface)

---

## Tips for Success

- ✅ **Create tasks first**: Start with `add` to populate your list
- ✅ **Check IDs**: Use `list` to see task IDs before update/delete/complete
- ✅ **Exit gracefully**: Use `exit` command rather than `Ctrl+C` when possible
- ⚠️ **Data is temporary**: Remember that tasks disappear on exit (Phase I limitation)
- 📚 **Read the contracts**: See `specs/001-phase-1-todo/contracts/task-operations.yaml`

---

## Getting Help

### Built-in Help

```
> help
```

Shows command reference with examples.

### Documentation

- **Specification**: `specs/001-phase-1-todo/spec.md`
- **Implementation Plan**: `specs/001-phase-1-todo/plan.md`
- **Data Model**: `specs/001-phase-1-todo/data-model.md`
- **API Contracts**: `specs/001-phase-1-todo/contracts/task-operations.yaml`

---

## What You've Learned

After completing this quickstart, you should understand:

1. ✅ How to run the Phase I Todo console application
2. ✅ All available commands and their usage
3. ✅ Session-based in-memory storage behavior
4. ✅ How layered architecture enables clean CLI adapter
5. ✅ Why this architecture supports future phases (II-V)

---

## Ready for More?

- **Implement features**: Run `/sp.tasks` to generate implementation tasks
- **View architecture**: Read `specs/001-phase-1-todo/plan.md` for detailed design
- **Understand domain**: Review `specs/001-phase-1-todo/data-model.md` for entity definitions
- **See contracts**: Check `specs/001-phase-1-todo/contracts/task-operations.yaml` for API definitions

Enjoy building your evolvable Todo system! 🚀
