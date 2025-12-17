# CL-a-ux

**AI Orchestrating AI for Daily Coding**

> *"Let AI watch your screen so you don't have to watch it code"*

CL-a-ux uses OpenAGI's Lux computer-use agent to automate Claude Code - one AI controls another AI to execute any coding task hands-free.

## Quick Start

```bash
# Setup
git clone https://github.com/ooiyeefei/cl-a-ux.git
cd cl-a-ux
python3 -m venv venv && source venv/bin/activate
pip install oagi
export OAGI_API_KEY=sk-...  # Get from https://developer.agiopen.org

# Run any coding task
python lux_claude.py /path/to/project "Your prompt here"
```

## Examples

```bash
# Excalidraw architecture diagram
python lux_claude.py ~/code/my-app "Create an excalidraw diagram with skill ccc-skills excalidraw"

# Streak challenge tracking
python lux_claude.py ~/code/my-app "/streak-new"
python lux_claude.py ~/code/my-app "/streak"
python lux_claude.py ~/code/my-app "/streak-stats"

# Code tasks
python lux_claude.py ~/code/my-app "Review this codebase"
python lux_claude.py ~/code/my-app "Write unit tests for the API"
python lux_claude.py ~/code/my-app "Find security vulnerabilities"

# Complex tasks (Thinker mode)
python lux_claude.py ~/code/my-app "Refactor authentication" --mode thinker
```

## How It Works

```
YOU → "generate diagram"
  → LUX (sees screen, clicks, types)
    → CLAUDE CODE (thinks, codes, delivers)
```

1. **Click '+' button** → Opens new iTerm tab
2. **cd to project** → Navigates to your project
3. **set_cc_bedrock** → Sets up credentials
4. **ccc** → Starts Claude Code
5. **Your prompt** → Executes any task

## Requirements

- macOS with iTerm
- Python 3.10+
- [OpenAGI API Key](https://developer.agiopen.org)
- Screen Recording permission for Terminal/iTerm

## Why CL-a-ux?

| Old Way | CL-a-ux Way |
|---------|-------------|
| Open terminal → cd → setup → start claude → type → wait | One command → walk away |

**AI Inception**: Using computer-vision AI to control a coding AI. Automation squared.

## License

MIT

---

Built for [OpenAGI Lux Hackathon](https://developer.agiopen.org)
