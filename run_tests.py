import json
import os
import sys

from agent import MODEL, ask, build_messages, read

if len(sys.argv) < 2:
    sys.exit("Usage: python run_tests.py VERSION [TEST_ID ...]   example: python run_tests.py v1 T01")

version, only = sys.argv[1], sys.argv[2:]
out_path = f"results_{version}{'_' + '_'.join(only) if only else ''}.md"
if os.path.exists(out_path):
    sys.exit(f"{out_path} already exists. Use a new version name.")

tests = json.loads(read("tests.json"))
with open(out_path, "w", encoding="utf-8") as out:
    out.write(f"# Results {version}\n\nModel: {MODEL}\n\nPrompt:\n\n```\n{read('prompt.txt')}\n```\n")
    for test in tests:
        if only and test["id"] not in only:
            continue
        print("Running", test["id"])
        job = test.get("job", read("job.txt"))
        resume = test.get("resume", read("resume.txt"))
        messages = build_messages(job, resume)

        out.write(f"\n## {test['id']} ({test['type']})\n\n")
        out.write(f"- Expected: {test['expected']}\n- Pass criterion: {test['criterion']}\n")
        out.write(f"- Job: {job.strip()}\n- Resume: {resume.strip()}\n\n")
        out.write(f"**Interviewer:** {ask(messages)}\n\n")
        for turn in test["turns"]:
            messages.append({"role": "user", "content": turn})
            out.write(f"**User:** {turn}\n\n")
            out.write(f"**Interviewer:** {ask(messages)}\n\n")
        out.write("- Result (pass/fail): \n- Why: \n")
        out.flush()

print("Saved to", out_path)