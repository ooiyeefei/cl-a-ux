#!/usr/bin/env python3
"""
CL-a-ux - AI Orchestrating AI for Daily Coding

Uses OpenAGI's Lux computer-use agent to automate Claude Code with any prompt or slash command.
One AI controls another AI to execute coding tasks hands-free.

Workflow:
1. Open new iTerm tab (click '+' button)
2. Navigate to specified project folder
3. Set up Bedrock credentials (set_cc_bedrock)
4. Start Claude Code (ccc)
5. Execute your custom prompt or slash command

Usage:
    python lux_claude.py <project_path> "<prompt>"

Examples:
    # Excalidraw diagram
    python lux_claude.py ~/code/my-app "Create an excalidraw diagram with skill ccc-skills excalidraw"

    # Streak challenge - create new
    python lux_claude.py ~/code/my-app "/streak-new"

    # Streak challenge - check in
    python lux_claude.py ~/code/my-app "/streak"

    # Streak challenge - view stats
    python lux_claude.py ~/code/my-app "/streak-stats"

    # Code review
    python lux_claude.py ~/code/my-app "Review this codebase and suggest improvements"

    # Write tests
    python lux_claude.py ~/code/my-app "Write unit tests for the API endpoints"

    # Fix bugs
    python lux_claude.py ~/code/my-app "Find and fix any bugs in the authentication module"

Prerequisites:
    1. Install oagi: pip install oagi
    2. Set OAGI_API_KEY environment variable
    3. Grant Screen Recording permission to Terminal/iTerm on macOS
"""

import argparse
import asyncio
import os
import sys
from pathlib import Path

# ============================================================================
# CONFIGURATION
# ============================================================================

# Your shell shortcuts - customize these if different
BEDROCK_SETUP_CMD = "set_cc_bedrock"  # Your shortcut to set Bedrock keys
CLAUDE_CODE_CMD = "ccc"               # Your shortcut to start Claude Code

# ============================================================================
# LUX AGENT IMPLEMENTATION
# ============================================================================

def get_workflow_todos(project_path: str, prompt: str) -> list[str]:
    """
    Generate the step-by-step todo list for the Lux agent.

    Args:
        project_path: Path to the project directory
        prompt: The prompt or slash command to execute in Claude Code

    Returns:
        List of todo steps for the TaskerAgent
    """
    return [
        # Step 1: Open a new tab in iTerm by clicking the '+' button
        "Click the '+' button in the top right of the iTerm window to open a new terminal tab.",

        # Step 2: Navigate to project
        f"Type 'cd {project_path}' and press Enter.",

        # Step 3: Set up Bedrock credentials
        f"Type '{BEDROCK_SETUP_CMD}' and press Enter.",

        # Step 4: Start Claude Code
        f"Type '{CLAUDE_CODE_CMD}' and press Enter.",

        # Step 5: Execute the user's prompt
        f"When Claude Code shows its interface, type this exact prompt and press Enter: {prompt}",
    ]


async def run_with_tasker_agent(project_path: str, prompt: str, verbose: bool = True):
    """
    Run the workflow using Lux TaskerAgent.

    TaskerAgent is best for:
    - Multi-step forms and structured workflows
    - Repeatable processes
    - Tasks with defined todos upfront

    Args:
        project_path: Path to the project directory
        prompt: The prompt or slash command to execute in Claude Code
        verbose: Whether to print progress information
    """
    try:
        from oagi import TaskerAgent, AsyncScreenshotMaker, AsyncPyautoguiActionHandler
    except ImportError:
        print("ERROR: oagi package not installed.")
        print("Install with: pip install oagi")
        sys.exit(1)

    todos = get_workflow_todos(project_path, prompt)

    if verbose:
        print("\n" + "=" * 60)
        print("CL-a-ux - AI Orchestrating AI for Daily Coding")
        print("=" * 60)
        print(f"\nProject: {project_path}")
        print(f"Prompt: {prompt[:60]}{'...' if len(prompt) > 60 else ''}")
        print(f"\nWorkflow ({len(todos)} steps):")
        for i, todo in enumerate(todos, 1):
            print(f"  {i}. {todo[:75]}{'...' if len(todo) > 75 else ''}")
        print("\n" + "=" * 60)
        print("Starting Lux agent - watch your screen!")
        print("=" * 60 + "\n")

    # Create TaskerAgent with appropriate model
    agent = TaskerAgent(model="lux-actor-1")

    agent.set_task(
        task=f"Automate Claude Code to execute a task for the project at {project_path}. The prompt to execute is: {prompt}",
        todos=todos,
    )

    # Execute the agent
    await agent.execute(
        instruction=f"""Execute each step carefully to run Claude Code with the given prompt.

CRITICAL RULES:
1. After Step 1 opens a new terminal tab, ALL subsequent steps MUST happen in that SAME tab.
2. Do NOT open any additional tabs after Step 1.
3. Do NOT type 'wait' or 'sleep' commands into the terminal.
4. The Bedrock credentials ({BEDROCK_SETUP_CMD}) are ONLY available in the tab where you ran that command.
5. Type the prompt EXACTLY as specified - do not modify it.""",
        action_handler=AsyncPyautoguiActionHandler(),
        image_provider=AsyncScreenshotMaker(),
    )

    if verbose:
        print("\n" + "=" * 60)
        print("Lux agent completed!")
        print("=" * 60 + "\n")


async def run_with_thinker(project_path: str, prompt: str, verbose: bool = True):
    """
    Run the workflow using Lux Thinker model directly.

    Thinker is best for:
    - Research tasks and ambiguous goals
    - Complex planning
    - Longer-running executions

    Args:
        project_path: Path to the project directory
        prompt: The prompt or slash command to execute in Claude Code
        verbose: Whether to print progress information
    """
    try:
        from oagi import Actor, AsyncScreenshotMaker, AsyncPyautoguiActionHandler
    except ImportError:
        print("ERROR: oagi package not installed.")
        print("Install with: pip install oagi")
        sys.exit(1)

    goal = f"""
    I need you to automate Claude Code to execute a task for a coding project.

    Here's what you need to do:
    1. Click the '+' button in the top right of the iTerm window to open a new terminal tab
    2. Type: cd {project_path} and press Enter
    3. Type: {BEDROCK_SETUP_CMD} and press Enter
    4. Type: {CLAUDE_CODE_CMD} and press Enter
    5. When Claude Code shows its interface, type this EXACT prompt and press Enter: {prompt}

    IMPORTANT: Type the prompt exactly as specified above. Do not modify it.
    """

    if verbose:
        print("\n" + "=" * 60)
        print("CL-a-ux (Thinker Mode) - AI Orchestrating AI for Daily Coding")
        print("=" * 60)
        print(f"\nProject: {project_path}")
        print(f"Prompt: {prompt[:60]}{'...' if len(prompt) > 60 else ''}")
        print("\nUsing Thinker model for complex reasoning...")
        print("=" * 60 + "\n")

    # Create Actor with Thinker model
    actor = Actor(model="lux-thinker-1")

    await actor.run(
        goal=goal,
        action_handler=AsyncPyautoguiActionHandler(),
        image_provider=AsyncScreenshotMaker(),
    )

    if verbose:
        print("\n" + "=" * 60)
        print("Lux Thinker completed!")
        print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="CL-a-ux - AI Orchestrating AI for Daily Coding via OpenAGI Lux",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    # Excalidraw diagram
    python lux_claude.py ~/code/my-app "Create an excalidraw diagram with skill ccc-skills excalidraw"

    # Streak challenge commands
    python lux_claude.py ~/code/my-app "/streak-new"
    python lux_claude.py ~/code/my-app "/streak"
    python lux_claude.py ~/code/my-app "/streak-stats"
    python lux_claude.py ~/code/my-app "/streak-list"

    # Code tasks
    python lux_claude.py ~/code/my-app "Review this codebase and suggest improvements"
    python lux_claude.py ~/code/my-app "Write unit tests for the API endpoints"
    python lux_claude.py ~/code/my-app "Find and fix security vulnerabilities"

    # Use Thinker mode for complex tasks
    python lux_claude.py ~/code/my-app "Refactor the entire authentication system" --mode thinker

Prerequisites:
    1. Install oagi: pip install oagi
    2. Set OAGI_API_KEY environment variable
    3. Grant Screen Recording permission to Terminal/iTerm on macOS
        """
    )

    parser.add_argument(
        "project_path",
        type=str,
        help="Path to the project directory"
    )

    parser.add_argument(
        "prompt",
        type=str,
        help="Prompt or slash command to execute in Claude Code (e.g., '/streak-new' or 'Review this code')"
    )

    parser.add_argument(
        "--mode",
        choices=["tasker", "thinker"],
        default="tasker",
        help="Agent mode: 'tasker' for structured steps (default), 'thinker' for complex reasoning"
    )

    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Reduce output verbosity"
    )

    args = parser.parse_args()

    # Validate project path
    project_path = os.path.abspath(os.path.expanduser(args.project_path))
    if not os.path.isdir(project_path):
        print(f"ERROR: Project path does not exist: {project_path}")
        sys.exit(1)

    # Validate prompt
    prompt = args.prompt.strip()
    if not prompt:
        print("ERROR: Prompt cannot be empty")
        sys.exit(1)

    # Check for API key
    if not os.environ.get("OAGI_API_KEY"):
        print("ERROR: OAGI_API_KEY environment variable not set")
        print("Get your API key from: https://developer.agiopen.org")
        print("Then: export OAGI_API_KEY=sk-...")
        sys.exit(1)

    verbose = not args.quiet

    # Run the appropriate agent
    if args.mode == "thinker":
        asyncio.run(run_with_thinker(project_path, prompt, verbose))
    else:
        asyncio.run(run_with_tasker_agent(project_path, prompt, verbose))


if __name__ == "__main__":
    main()
