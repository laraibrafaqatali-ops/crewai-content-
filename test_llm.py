import os, time
from dotenv import load_dotenv
load_dotenv()
from crewai import LLM

model = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-20b")
key = os.getenv("GROQ_API_KEY", "")
print("Model:", model, "| key loaded:", bool(key), "| starts gsk_:", key.startswith("gsk_"))
llm = LLM(model=model, api_key=key, timeout=60, max_retries=1)
start = time.time()
try:
    print("Reply:", llm.call("Say hello in one short sentence."))
    print(f"OK in {time.time() - start:.1f}s")
except Exception as exc:
    print(f"FAILED after {time.time() - start:.1f}s:", exc)