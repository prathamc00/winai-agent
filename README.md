# Windows AI Agent

An intelligent Windows automation agent that uses natural language processing to understand user commands and execute Windows automation tasks.

## 🚀 Overview

The Windows AI Agent processes natural language commands and converts them into automated Windows actions. It features a modular architecture with separate backend AI services and frontend interfaces for seamless user interaction.

## 🏗️ Architecture

```
windows-ai-agent/
├── backend/                    # AI Backend Services
│   ├── api/                   # FastAPI REST API
│   ├── nlp/                   # Natural Language Processing
│   ├── vision/                # Computer Vision
│   ├── reasoning/             # Task Planning & Decision Making
│   └── memory/                # User Preferences & Learning
├── system_integration/        # Frontend & System Integration
│   ├── automation/           # Windows Automation Engine
│   ├── frontend/             # User Interfaces
│   └── tests/                # Integration Tests
└── docs/                     # Documentation
```

## ✨ Features

### Current Implementation
- **Natural Language Processing**: Parse user commands into structured data
- **Intent Classification**: Identify automation tasks (open apps, click elements, etc.)
- **Entity Extraction**: Extract applications, file paths, coordinates, and more
- **REST API**: FastAPI-based backend with automatic documentation
- **Modular Design**: Separate services for NLP, vision, reasoning, and feedback

### Planned Features
- **Computer Vision**: Screen analysis and object detection
- **Task Planning**: Multi-step automation workflows
- **Learning System**: Adaptive behavior based on user feedback
- **Desktop UI**: Native Windows interface
- **Web Interface**: Browser-based control panel

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- Windows 10/11
- Git

### Setup

1. **Clone the repository**
```bash
git clone <repository-url>
cd windows-ai-agent
```

2. **Install backend dependencies**
```bash
cd backend
pip install -r requirements.txt
```

3. **Start the API server**
```bash
python run_server.py
```

The API will be available at `http://localhost:8000`

## 📖 Usage

### API Documentation
Visit `http://localhost:8000/docs` for interactive API documentation.

### NLP Parse Endpoint

**POST** `/nlp/parse`

Parse natural language commands for Windows automation:

```json
{
  "text": "open notepad and type hello world",
  "include_entities": true,
  "include_intent": true
}
```

**Response:**
```json
{
  "original_text": "open notepad and type hello world",
  "processed_text": "open notepad and type hello world",
  "entities": [
    {
      "text": "notepad",
      "label": "APPLICATION",
      "start": 5,
      "end": 12,
      "confidence": 0.8
    }
  ],
  "intent": {
    "intent": "OPEN_APPLICATION",
    "confidence": 0.75
  },
  "tokens": ["open", "notepad", "and", "type", "hello", "world"],
  "success": true
}
```

### Supported Commands

#### Application Control
- "open notepad"
- "close chrome"
- "launch calculator"

#### UI Interaction
- "click on save button"
- "type hello world"
- "press enter"

#### Navigation
- "scroll down"
- "go to google.com"
- "take screenshot"

#### File Operations
- "save file as document.txt"
- "copy file to desktop"

## 🧪 Testing

### Test the NLP Pipeline
```bash
cd backend
python test_nlp.py
```

### Run Backend Tests
```bash
cd backend
python -m pytest tests/
```

### Integration Tests
```bash
cd system_integration
python -m pytest tests/
```

## 🔧 Development

### Project Structure

#### Backend (Dev 1: AI Backend Specialist)
- **API Layer**: FastAPI routes and schemas
- **NLP Module**: Text processing, intent classification, entity extraction
- **Vision Module**: Screen capture and analysis (planned)
- **Reasoning Module**: Task planning and decision making (planned)
- **Memory Module**: User preferences and learning (planned)

#### System Integration (Dev 2: Frontend & System Integration)
- **Automation Engine**: Windows API integration and task execution
- **Frontend Interfaces**: Desktop and web UIs
- **Integration Tests**: End-to-end testing

### Adding New Intents

1. Update `backend/nlp/intent_classifier.py`:
```python
self.intent_patterns["NEW_INTENT"] = [
    "keyword1", "keyword2", "phrase"
]
```

2. Test the new intent:
```bash
python test_nlp.py
```

### Adding New Entity Types

1. Update `backend/nlp/entity_extractor.py`:
```python
self.patterns["NEW_ENTITY"] = [
    r'regex_pattern_here'
]
```

## 📊 Workflow

The agent follows this processing workflow:

1. **User Input** → Natural language command
2. **NLP Processing** → Text preprocessing, entity extraction, intent classification
3. **Task Planning** → Convert parsed data into executable steps
4. **Execution** → Perform Windows automation actions
5. **Feedback** → Learn from results and user corrections

## 🔌 API Endpoints

### NLP Service
- `POST /nlp/parse` - Parse natural language text
- `GET /nlp/health` - Service health check
- `GET /nlp/intents` - List supported intents
- `GET /nlp/entities` - List supported entity types

### Status Service
- `GET /status/health` - General health check
- `GET /status/` - System status overview

### Future Endpoints
- `POST /vision/analyze` - Screen analysis
- `POST /reasoning/plan` - Task planning
- `POST /feedback/submit` - User feedback

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code style
- Add tests for new features
- Update documentation for API changes
- Use type hints for better code clarity

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🐛 Troubleshooting

### Common Issues

**Server won't start:**
- Check if port 8000 is available
- Verify Python dependencies are installed
- Check Python version (3.8+ required)

**NLP parsing errors:**
- Ensure all required packages are installed
- Check input text format
- Review error messages in API response

**Import errors:**
- Verify Python path includes backend directory
- Check all `__init__.py` files are present

## 📞 Support

For questions and support:
- Create an issue on GitHub
- Check the documentation in `/docs`
- Review API documentation at `/docs` endpoint

## 🗺️ Roadmap

- [ ] Complete computer vision module
- [ ] Implement task planning and reasoning
- [ ] Add Windows automation execution
- [ ] Build desktop UI interface
- [ ] Implement learning and feedback system
- [ ] Add web-based control panel
- [ ] Support for custom automation scripts
- [ ] Multi-language support