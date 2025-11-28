from openai import AzureOpenAI
from dotenv import load_dotenv
import os, json, base64, re

from automation_tools import track_url_and_capture
from screen_shot_prompt import screen_shot_prompt
from agent_llm import ask_agent_for_action
from tool_executor import execute_tool

load_dotenv()

# ------------------------------------------------
# LLM Vision — Screenshot → UI JSON
# ------------------------------------------------
def analyze_screenshot_with_llm(screenshot_path):
    client = AzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
        azure_endpoint=os.getenv("AZURE_OPENAI_API_BASE"),
        azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT")
    )

    with open(screenshot_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")

    prompt = screen_shot_prompt.replace("{screentshot}", "[SCREENSHOT]")

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[
            {"role": "user",
             "content": [
                 {"type": "text", "text": prompt},
                 {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}}
             ]}
        ],
        max_tokens=4000,
        temperature=0.1
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except:
        m = re.search(r"{[\s\S]*}", content)
        if m:
            return json.loads(m.group())
        return None


# ------------------------------------------------
# CHATGPT-STYLE AGENT LOOP  (FIXED)
# ------------------------------------------------
def run_agent(task_prompt, start_url="https://www.youtube.com/"):

    print("\n🤖 Starting Agentic Mode")
    print("📝 TASK:", task_prompt)

    generator = track_url_and_capture(start_url)
    page = None  # assigned after first yield

    for screenshot_path in generator:

        # FIX: page becomes available after the generator starts
        if page is None and hasattr(track_url_and_capture, "page"):
            page = track_url_and_capture.page
            print("✅ Page object received")

        print(f"\n📸 New screenshot: {screenshot_path}")

        # 1. Perception
        ui_json = analyze_screenshot_with_llm(screenshot_path)

        json_path = screenshot_path.replace(".png", "_ui.json")
        with open(json_path, "w") as f:
            json.dump(ui_json, f, indent=4)
        print(f"💾 Saved UI JSON: {json_path}")

        # 2. Reasoning + Planning
        agent_action = ask_agent_for_action(task_prompt, ui_json)

        if agent_action.get("done"):
            print("\n🎉 Agent finished the task!")
            break

        # 3. Action Execution
        execute_tool(agent_action, page)

    print("\n🏁 Agent Session Ended")
