# How AI Coding Agents Actually Work 🤖⚡ | The ReAct Loop in 10 Lines of Python (Code & Chill #08)
# Senior Rule: Agents beat raw LLMs because feedback loops turn errors into context.

# --- ❌ ONE-SHOT LLM PROMPTING ---
code = llm('Write a full payment API')
exec(code)
# -> ImportError / Hallucinated method 💥

# --- ✅ AGENTIC ReAct LOOP (Self-Healing) ---
while not finished:
    call = llm.generate(messages, tools=TOOLS)
    result = execute_tool(call) # Run pytest!
    messages.append(result)     # See error & fix
    finished = (call.name == 'done') ⚡
