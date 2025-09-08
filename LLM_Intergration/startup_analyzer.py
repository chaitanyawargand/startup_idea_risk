import os
import requests
HF_TOKEN = os.environ["HF_TOKEN"]
ANALYSIS_API = "https://router.huggingface.co/v1/chat/completions"
analysis_headers = {"Authorization": f"Bearer {HF_TOKEN}"}
def analyze(startup_idea):
    payload = {
        "model": "moonshotai/Kimi-K2-Instruct-0905:together",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an experienced VC investor. "
                    "Always return output in the following structured format:\n\n"
                    "# Deal Memo – [Working Title]\n"
                    "#1. Core Thesis\n"
                    "# 2. Market (Score: X/10)\n"
                    "# 3. Product & Defensibility (Score: X/10)\n"
                    "# 4. Business Model (Score: X/10)\n"
                    "# 5. Go-to-Market (Score: X/10)\n"
                    "# 6. Risks\n"
                    "# 7. Opportunities\n"
                    "# 8. Investor Takeaway\n"
                    "## Final Scoring\n"
                    "- Market: X/10\n"
                    "- Product: X/10\n"
                    "- Business Model: X/10\n"
                    "- Go-to-Market: X/10\n"
                    "- Overall: X/10\n\n"
                    "**Decision:** Pass / Invest with conditions / Invest"
                )
            },
            {
                "role": "user",
                "content": (
                    f"Startup Idea: {startup_idea}\n\n"
                    "Write a structured deal memo using the above format. "
                    "Keep it concise but insightful."
                )
            }
        ]
    }
    response = requests.post(ANALYSIS_API, headers=analysis_headers, json=payload)
    result = response.json()
    return result["choices"][0]["message"]["content"]

SUMMARIZE_API = "https://router.huggingface.co/v1/chat/completions"
summarize_headers = {"Authorization": f"Bearer {HF_TOKEN}"}

def summarize(text):
    payload = {
        "model": "moonshotai/Kimi-K2-Instruct-0905:together",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a summarization assistant. "
                    "Return output ONLY in this format:\n\n"
                    "### Risks\n- ...\n\n### Opportunities\n- ..."
                )
            },
            {"role": "user", "content": f"Summarize this investor memo:\n{text}"}
        ]
    }
    response = requests.post(SUMMARIZE_API, headers=summarize_headers, json=payload)
    result = response.json()
    return result["choices"][0]["message"]["content"]
if __name__ == "__main__":
    startup_idea = input("Enter your startup idea: ")

    print("\nAnalyzing startup idea...\n")
    analysis = analyze(startup_idea)
    print("== Full Investor Analysis ==")
    print(analysis)

    print("\nSummarizing risks & opportunities...\n")
    summary = summarize(analysis)
    print("==Summary of Risks & Opportunities==")
    print(summary)

