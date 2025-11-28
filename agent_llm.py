from openai import AzureOpenAI
import os, json, re
from agent_prompt import agent_system_prompt

def ask_agent_for_action(task, ui_json):
    client = AzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
        azure_endpoint=os.getenv("AZURE_OPENAI_API_BASE"),
        azure_deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT")
    )

    msg = f"Task: {task}\n\nUI:\n{json.dumps(ui_json, indent=2)}"

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[
            {"role": "system", "content": agent_system_prompt},
            {"role": "user", "content": msg}
        ],
        max_tokens=2000,
        temperature=0.1
    )

    content = response.choices[0].message.content

    # Extract JSON
    try:
        return json.loads(content)
    except:
        match = re.search(r"{[\s\S]*}", content)
        if match:
            return json.loads(match.group())
        return {"tool": "noop", "params": {}}
