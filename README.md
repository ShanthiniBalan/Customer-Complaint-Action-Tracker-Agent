# 🧠 Customer Complaint → Root Cause → Action Tracker

An AI-powered **multi-agent automation system** that reads customer complaints, determines the **root cause**, suggests **corrective actions**, calculates **SLA deadlines**, and generates a **professional customer-facing response** — fully end-to-end.

This project is built for **Enterprise AI Agents** and follows a **Planner → Worker → Evaluator** workflow to ensure accuracy, traceability, and quality of output.

---

## 🚀 Problem it solves
Customer support teams deal with thousands of tickets daily across email, chats, apps, and calls. Manual triage causes:

- Slow ticket assignment
- Misclassification across departments
- SLA breaches
- Increased customer frustration
- Higher churn rate

This system **automates the triage and resolution preparation process**, improving both customer experience and support efficiency.

---

## 🧠 Multi-Agent Architecture

| Agent | Responsibility |
|-------|----------------|
| **Planner Agent** | Classifies complaint → department, severity & tasks required |
| **Worker Agent** | Determines root cause → generates corrective actions + SLA + customer message |
| **Evaluator Agent** | Validates the Worker output for clarity, tone & policy compliance |

Supporting modules:

- **SessionMemory** for handling user + conversation context
- **Tools** such as sentiment, KB search, summary, ticket mock API
- **ContextBuilder** for curated prompt construction
- **Observability** for JSON logs through every step
- **A2A Protocol** for structured agent-to-agent messages

---

## 🔄 End-to-End Flow

Customer Complaint
↓
Planner Agent
↓
Worker Agent
↓
Evaluator Agent
↓
Final Customer Response + SLA + Ticket


---

## 📂 Project Structure



project/
agents/
planner.py
worker.py
evaluator.py
tools/
tools.py
memory/
session_memory.py
core/
context_engineering.py
observability.py
a2a_protocol.py
main_agent.py
app.py
run_demo.py
requirements.txt




---

## ▶️ Demo

Run a demo end-to-end resolution from a single command:

```bash
python project/run_demo.py


Sample expected output:
"Dear Customer,
Thank you for reaching out...
(contains SLA, empathy, department & next steps)"


🔍 Example Complaint Tests
Complaint	Expected Department	Expected Severity
“I cancelled my order but refund not received”	Billing & Payments	High
“My package never arrived”	Delivery & Logistics	High
“App crashes after login”	Technical Support	Medium
“How to change email ID?”	General Support	Medium
🌟 Features

🔹 Fully automated root-cause + corrective actions

🔹 Dynamic SLA handling based on severity

🔹 Empathetic, professional customer messaging

🔹 Ticket ID generation for every session

🔹 JSON logs for auditing and observability

🔹 Works offline — no API dependencies

🔮 Future Enhancements
Category	Planned Improvements
Integrations	Jira, Zendesk, Freshdesk
AI	RAG over KB articles, multilingual support
Analytics	SLA dashboard & root-cause breakdown
UX	FastAPI / Web UI frontend

🤝 Contribution

Pull requests are welcome!
If you encounter issues or have feature ideas, feel free to open a GitHub issue.


📜 License

MIT License — free for commercial and academic use.

⭐ If you like this project, please give the repository a star!

---

If you'd like, I can also generate for your GitHub repo:

🔹 Project banner image  
🔹 Badges (build / license / stars / Python version)  
🔹 Auto-generated tags & SEO keywords  
🔹 Full description for GitHub Releases page  

Just say **“Generate GitHub assets”** 🚀