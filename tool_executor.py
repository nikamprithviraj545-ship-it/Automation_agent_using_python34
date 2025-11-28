from automation_tools import (
    click, input_text, scroll,
    scroll_to_top, scroll_to_bottom
)

def execute_tool(agent_action, page):
    tool = agent_action.get("tool")
    params = agent_action.get("params", {})

    print(f"\n⚙ Executing tool: {tool}  params={params}")

    if tool == "click":
        click(page, params["x"], params["y"])

    elif tool == "input_text":
        input_text(page, params["x"], params["y"], params["text"])

    elif tool == "scroll":
        scroll(page, params.get("x", 0), params.get("y", 500))

    elif tool == "scroll_to_top":
        scroll_to_top(page)

    elif tool == "scroll_to_bottom":
        scroll_to_bottom(page)

    else:
        print("❌ Unknown or NOOP tool")
