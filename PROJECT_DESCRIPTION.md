# CL-a-ux - AI Orchestrating AI for Daily Coding

**Project Name:** CL-a-ux (Claude + Lux)

**Tagline:** *"Let AI watch your screen so you don't have to watch it code"*

---

## What is CL-a-ux?

CL-a-ux uses OpenAGI's Lux computer-use agent to automate Claude Code - creating a universal interface where **one AI controls another AI** to execute any coding task hands-free.

```bash
# One command. Any task. Zero manual intervention.
python lux_claude.py ~/code/my-project "Create an architecture diagram"
python lux_claude.py ~/code/my-project "/streak-new"
python lux_claude.py ~/code/my-project "Write unit tests for the API"
```

---

## The Creative Insight

### Problem
Developers use AI coding assistants daily, but still need to:
- Manually open terminals
- Navigate to project directories
- Set up credentials/environment
- Type prompts
- Wait and watch

**What if AI could do all of that for you?**

### Solution: AI Controlling AI

CL-a-ux creates a **meta-automation layer**:

```
┌─────────────────────────────────────────────────────────┐
│  YOU                                                    │
│   └─→ "Generate excalidraw diagram for my-project"      │
└─────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────┐
│  LUX (Computer-Use Agent)                               │
│   • Sees your screen                                    │
│   • Clicks '+' to open new terminal tab                 │
│   • Types: cd ~/code/my-project                         │
│   • Types: set_cc_bedrock (credentials)                 │
│   • Types: ccc (starts Claude Code)                     │
│   • Types your prompt when Claude Code is ready         │
└─────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────┐
│  CLAUDE CODE                                            │
│   • Analyzes codebase                                   │
│   • Generates diagrams / writes tests / reviews code    │
│   • Executes your actual coding task                    │
└─────────────────────────────────────────────────────────┘
```

---

## Why This is Creative

### 1. **AI Inception**
Using computer-vision AI to control a coding AI - it's automation squared. Lux doesn't just execute commands; it *watches the screen* and *waits* for Claude Code to be ready before typing.

### 2. **Universal Prompt Interface**
One CLI for infinite possibilities:
- Generate architecture diagrams
- Track learning challenges with streak plugins
- Code review, test writing, bug fixing
- Any Claude Code skill or slash command

### 3. **Daily Workflow Automation**
Not a demo - a **practical tool** for real developer workflows:

| Task | Old Way | CL-a-ux Way |
|------|---------|-------------|
| Generate diagram | Open terminal → cd → setup creds → start claude → type prompt → wait | `python lux_claude.py ~/proj "diagram"` → walk away |
| Track learning streak | Same manual steps | `python lux_claude.py ~/proj "/streak"` |
| Code review | Same manual steps | `python lux_claude.py ~/proj "review this"` |

### 4. **Hands-Free Coding**
Start the command, grab coffee, come back to results. The AI duo handles:
- Terminal navigation
- Environment setup
- Waiting for tools to load
- Executing your intent

---

## Real Examples

```bash
# Architecture visualization (Excalidraw skill)
python lux_claude.py ~/code/api-server \
  "Create an excalidraw diagram with skill ccc-skills excalidraw"

# Streak challenge tracking (Streak skill)
python lux_claude.py ~/code/rust-learning "/streak-new"
python lux_claude.py ~/code/rust-learning "/streak"
python lux_claude.py ~/code/rust-learning "/streak-stats"

# Code quality tasks
python lux_claude.py ~/code/webapp "Review for security vulnerabilities"
python lux_claude.py ~/code/webapp "Write E2E tests for checkout flow"
python lux_claude.py ~/code/webapp "Refactor auth module" --mode thinker
```

---

## Tech Stack

- **OpenAGI Lux** (`lux-actor-1`) - Computer-use agent for screen control
- **Claude Code** - AI coding assistant (via AWS Bedrock)
- **Python** - Orchestration layer
- **TaskerAgent** - Structured multi-step workflow execution

---

## Key Innovation

> **"The best interface is no interface"**

CL-a-ux eliminates the gap between *intent* and *execution*. You declare what you want, and two AIs collaborate - one watching and clicking, one thinking and coding - to deliver results.

This is computer-use AI applied to the most common developer task: **working with AI coding assistants**.

---

## Future Vision

- **Scheduled coding tasks**: "Every morning, run code review on yesterday's commits"
- **Multi-project orchestration**: "Update dependencies across all my repos"
- **CI/CD integration**: Trigger CL-a-ux from pipelines for automated documentation
- **Voice activation**: "Hey Lux, generate tests for the new feature"

---

## Try It

```bash
# Setup
git clone https://github.com/ooiyeefei/cl-a-ux.git
cd cl-a-ux
python3 -m venv venv && source venv/bin/activate
pip install oagi
export OAGI_API_KEY=sk-...  # Get from https://developer.agiopen.org

# Run any coding task
python lux_claude.py /path/to/your/project "Your prompt here"
```

---

**CL-a-ux** - Because the future of coding isn't just AI writing code. It's AI *operating* the tools that write code.
