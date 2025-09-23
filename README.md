# Windows AI Agent

An intelligent Windows automation agent that uses natural language processing to understand user commands and execute Windows automation tasks.

## 🚀 Overview

The Windows AI Agent processes natural language commands and converts them into automated Windows actions. It features a modular architecture with separate backend AI services and frontend interfaces for seamless user interaction.

## 🏗️ Architecture

```
windows-ai-agent/
│
├── backend/                              # Dev 1: AI Backend Specialist
│   ├── api/                              # FastAPI service
│   │   ├── main.py                       # FastAPI entrypoint
│   │   ├── routes/
│   │   │   ├── nlp.py                    # NLP route
│   │   │   ├── vision.py                 # Screen analysis route
│   │   │   ├── reasoning.py              # Planning route
│   │   │   ├── feedback.py               # Feedback & learning route
│   │   │   └── status.py                 # Health/status
│   │   ├── schemas/                      # Pydantic models for I/O
│   │   └── utils/                        # Shared backend helpers
│   │
│   ├── nlp/                              # NLP processing
│   │   ├── intent_classifier.py
│   │   ├── entity_extractor.py
│   │   └── preprocessing.py
│   │
│   ├── vision/                           # Computer vision
│   │   ├── screen_capture.py
│   │   ├── object_detection.py
│   │   └── text_recognition.py
│   │
│   ├── reasoning/                        # Agent reasoning
│   │   ├── planner.py
│   │   └── decision_maker.py
│   │
│   ├── memory/                           # Conversation & learning
│   │   ├── user_prefs.py
│   │   ├── conversation.py
│   │   └── error_logs.py
│   │
│   ├── tests/                            # Backend unit tests
│   └── requirements.txt
│
├── system_integration/                   # Dev 2: Frontend & System Integration
│   ├── automation/                       # Windows automation
│   │   ├── pyautogui_actions.py
│   │   ├── windows_api.py
│   │   ├── winappdriver.py
│   │   ├── executor.py                   # Executes task plans from backend
│   │   └── test_automation.py
│   │
│   ├── frontend/                         # User interface
│   │   ├── desktop/                      # Tkinter/PyQt based desktop UI
│   │   │   ├── main_ui.py
│   │   │   └── widgets/
│   │   ├── web/                          # React/Vite optional web UI
│   │   │   ├── public/
│   │   │   └── src/
│   │   │       ├── components/
│   │   │       ├── pages/
│   │   │       ├── services/             # Calls backend APIs
│   │   │       ├── store/                # State management
│   │   │       └── App.jsx
│   │   └── package.json
│   │
│   ├── tests/                            # System integration tests
│   │   ├── test_executor.py
│   │   ├── test_ui.py
│   │   └── test_end2end.py
│   │
│   └── scripts/                          # Helper scripts for Dev 2
│       ├── run_ui.sh
│       └── run_tests.sh
│
├── docs/                                 # Documentation
│   ├── architecture.md                   # System architecture
│   ├── api_spec.md                       # Shared API contract (JSON schemas)
│   ├── setup_guide.md                    # Setup instructions
│   └── user_manual.md                    # End-user guide
│
├── scripts/                              # Deployment scripts (shared)
│   └── build_docker.sh
│
├── docker-compose.yml                    # Run backend + frontend together
└── README.md                             # Project overview

## 📊 Workflow

The agent follows this processing workflow:

1. **User Input** → Natural language command
2. **NLP Processing** → Text preprocessing, entity extraction, intent classification
3. **Task Planning** → Convert parsed data into executable steps
4. **Execution** → Perform Windows automation actions
5. **Feedback** → Learn from results and user corrections

