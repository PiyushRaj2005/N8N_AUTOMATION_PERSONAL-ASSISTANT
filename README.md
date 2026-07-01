
# 🚀 Personal AI Productivity Agent (n8n Workflow)

![Workflow Architecture](./assets/workflow.png)

## 📌 Overview

This project is a **centralized AI-powered personal productivity system** built using **n8n**. It functions as a single intelligent agent capable of executing real-world actions based on natural language input.

Instead of switching between multiple apps, this system allows you to manage your **emails, tasks, notes, expenses, calendar, and search** through one unified AI interface.

---

## 🧠 Core Concept

The goal of this project is to move beyond simple chatbots and build an AI that can:

- Understand user intent  
- Select appropriate tools dynamically  
- Execute actions across multiple services  
- Maintain memory for context-aware responses  

---

## 🏗️ Architecture

### 1. Webhook (Entry Point)

- Acts as the input interface for the system  
- Receives user queries via API or frontend  
- Forwards requests to the AI Agent  

---

### 2. AI Agent (Central Brain)

The AI Agent is responsible for:

- Interpreting user input using an OpenAI Chat Model  
- Using memory to maintain context across interactions  
- Selecting and invoking the correct tools  
- Managing multi-step workflows  

#### Components:
- **OpenAI Chat Model**
- **Simple Memory**
- **Tool Routing Logic**

---

### 3. Tool Integrations

The system is built around modular tools that the AI agent can call based on intent.

---

## 🔧 Features & Use Cases

### 🌐 Google Search
**Function:** Perform real-time web queries  

**Use Cases:**
- Research topics  
- Fetch latest information  
- Answer dynamic queries  

---

### 📅 Calendar Management
**Functions:**
- Create events  
- Retrieve events  

**Use Cases:**
- "Schedule a meeting tomorrow at 5 PM"  
- "What’s on my calendar today?"  

---

### 📧 Gmail Integration
**Functions:**
- Read emails  
- Send emails  

**Use Cases:**
- "Send an email to my professor"  
- "Show my latest emails"  

---

### 📝 Notes Management
**Functions:**
- Create notes  
- Update notes  
- Retrieve notes  

**Use Cases:**
- Store ideas  
- Maintain project notes  
- Update important information  

---

### 💰 Expense Tracking
**Functions:**
- Add expenses  
- Retrieve expenses  
- Perform calculations  

**Use Cases:**
- "Add ₹500 for food"  
- "Show my weekly expenses"  

---

### ✅ Task Management
**Functions:**
- Create tasks  
- Retrieve tasks  
- Delete tasks  

**Use Cases:**
- "Add task: complete assignment"  
- "Show my pending tasks"  

---

## 🔁 Execution Flow

1. User sends request → Webhook  
2. Webhook forwards request → AI Agent  
3. AI Agent:
   - Interprets intent  
   - Selects appropriate tool(s)  
4. Tool executes action  
5. Response returned via Webhook  

---

## ⚡ Example Workflows

### Example 1
**Input:**
```

Schedule a meeting tomorrow at 5 and add a task to prepare slides

```

**Execution:**
- Calendar Tool → creates event  
- Task Tool → creates task  

---

### Example 2
**Input:**
```

Summarize my emails and create tasks from important ones

```

**Execution:**
- Gmail → fetch emails  
- AI → summarize  
- Task Tool → create tasks  

---

### Example 3
**Input:**
```

I spent ₹300 on groceries

```

**Execution:**
- Expense Tool → logs expense  

---

## 🧩 Design Principles

- **Modular Architecture:** Each tool is independent and reusable  
- **Scalability:** Easy to add new tools and capabilities  
- **Centralized Intelligence:** One AI agent controls everything  
- **Context Awareness:** Memory enables smarter interactions  

---

## 🚀 Setup Instructions

1. Install and run **n8n**
2. Import the workflow JSON
3. Configure credentials:
   - OpenAI API Key  
   - Google OAuth (Gmail + Calendar)  
4. Activate the workflow  
5. Use the webhook endpoint to send requests  

---

## 🔮 Future Improvements

- Voice assistant integration  
- WhatsApp / Telegram support  
- Advanced planning agent  
- Analytics dashboard (tasks, expenses, productivity)  


## 📌 Summary

This project demonstrates how AI can move beyond conversation and become a **practical execution layer for daily tasks**. It combines multiple services into one intelligent system, making it a strong example of real-world AI orchestration.

```
