# MUNVerse – Agentic AI Model United Nations Simulator

## Overview

MUNVerse is an Agentic AI platform that simulates a United Nations debate using multiple autonomous AI agents.

Each AI agent has its own responsibility:

- Research Agent
- Moderator Agent
- India Delegate
- USA Delegate
- China Delegate
- Judge Agent
- Resolution Agent

Unlike a chatbot, MUNVerse follows an orchestrated multi-agent workflow where autonomous agents collaborate to complete a UN debate.

---

## Features

- Multi-Agent AI Debate
- Research Generation
- Opening Statements
- Rebuttal Round
- Closing Statements
- Judge Evaluation
- Resolution Generation
- Debate Memory
- FastAPI Backend
- Modern React/Lovable Frontend

---

## Tech Stack

### Backend
- Python
- FastAPI
- Gemini API
- REST APIs

### Frontend
- React
- Lovable
- CSS

---

## Agent Workflow

Research Agent
↓

Moderator Agent
↓

India → USA → China

↓

Rebuttal Round

↓

Closing Statements

↓

Judge Agent

↓

Resolution Agent

---

## Folder Structure

app/
├── agents/
├── config/
├── memory/
├── orchestrator/
├── main.py

frontend/

requirements.txt

README.md

---

## Future Improvements

- More countries
- Live streaming responses
- Voice-enabled debates
- Voting system
- Debate analytics
- PDF resolution export