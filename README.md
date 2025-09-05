# Multi-Agent AI Research Assistant

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111.0-green.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.37.1-red.svg)](https://streamlit.io/)

A production-ready multi-agent AI system that performs end-to-end research, generates structured summaries, validates factual accuracy, and produces professional reports with interactive charts and tables.

Built with **LangChain, CrewAI, OpenAI GPT, Pinecone, FastAPI, and Streamlit**.

## 📋 Table of Contents

- [✨ Features](#-features)
- [🏗️ Architecture](#️-architecture)
- [📋 Prerequisites](#-prerequisites)
- [⚙️ Installation](#️-installation)
- [🔧 Configuration](#-configuration)
- [🚀 Usage](#-usage)
- [📚 API Documentation](#-api-documentation)
- [🧪 Testing](#-testing)
- [🐳 Docker Deployment](#-docker-deployment)
- [🤝 Contributing](#-contributing)
- [🔒 Security](#-security)
- [📌 Roadmap](#-roadmap)
- [📜 License](#-license)
- [📞 Support](#-support)

## ✨ Features

### 🤖 AI Agents
- **🧑‍🔬 Research Agent** - Fetches and analyzes documents from multiple sources
- **📝 Summarizer Agent** - Condenses findings into structured, actionable insights
- **🔍 Critic Agent** - Validates factual accuracy and relevance of information

### 📊 Reporting & Visualization
- **📈 Interactive Charts** - EV adoption trends, competitor analysis, market share
- **📋 Structured Reports** - Auto-generated PDF and Markdown reports
- **📊 Data Tables** - Comprehensive tabular data presentation
- **🎨 Professional Visuals** - Publication-ready graphics and infographics

### 🛠️ Technical Stack
- **⚡ FastAPI Backend** - High-performance REST API with automatic documentation
- **🎨 Streamlit Frontend** - Interactive web interface for queries and visualization
- **☁️ Pinecone Vector DB** - Semantic search and knowledge retrieval
- **🔄 Async Processing** - Non-blocking pipeline execution with job tracking

## 🏗️ Architecture

```mermaid
graph TB
    A[Streamlit Frontend] --> B[FastAPI Backend]
    B --> C[Research Agent]
    B --> D[Summarizer Agent]
    B --> E[Critic Agent]
    C --> F[Pinecone Vector DB]
    D --> G[Report Generator]
    E --> G
    G --> H[PDF Export]
    G --> I[Chart Generation]
    G --> J[Data Storage]
```

### Project Structure
```
multi-agent-assistant/
├── agents/               # AI agent implementations
│   ├── researcher.py     # Research and data collection
│   ├── summarizer.py     # Content summarization
│   └── critic.py         # Factual validation
├── backend/              # FastAPI microservice
│   ├── app.py           # Main API application
│   ├── pipeline.py      # Orchestration logic
│   ├── export_utils.py  # Report generation utilities
│   └── charts.py        # Visualization components
├── frontend/            # Streamlit web interface
│   └── streamlit_app.py # User interface
├── data/                # Generated reports and charts
├── tests/               # Test suites
├── requirements.txt     # Python dependencies
├── Dockerfile          # Container configuration
├── docker-compose.yml  # Multi-container setup
└── Makefile           # Development automation
```

## 📋 Prerequisites

- **Python**: 3.8 or higher
- **OpenAI API Key**: For GPT model access
- **Pinecone Account**: For vector database storage
- **Git**: Version control system

## ⚙️ Installation

### 1. Clone the Repository
```bash
git clone https://github.com/Zeeshan2912/Multi-Agent-AI-Research-Assistant.git
cd multi-agent-assistant
```

### 2. Create Virtual Environment
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate   # macOS/Linux
# or
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:

```env
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Pinecone Configuration
PINECONE_API_KEY=your_pinecone_api_key_here
PINECONE_ENV=your_pinecone_environment_here

# Optional: Application Settings
APP_ENV=development
LOG_LEVEL=INFO
```

### API Keys Setup
1. **OpenAI**: Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. **Pinecone**: Create account at [Pinecone](https://www.pinecone.io/) and get your API key

## 🚀 Usage

### Start the Backend Service
```bash
cd backend
uvicorn app:app --reload --port 8000
```
Access the API documentation at: http://127.0.0.1:8000/docs

### Start the Frontend Interface
```bash
cd frontend
streamlit run streamlit_app.py
```
Open your browser to: http://localhost:8501

### Example Workflow

**Query**: "Market research on EV adoption in India by 2030"

**Pipeline Output**:
1. **Executive Summary** - Structured market analysis
2. **Data Validation** - Critic agent verification notes
3. **Interactive Charts** - EV adoption trend visualization
4. **Competitor Analysis** - Market share comparison
5. **PDF Report** - Professional downloadable report

## 📚 API Documentation

### Endpoints

#### POST `/run_pipeline`
Initiates the research pipeline with specified parameters.

**Request Body**:
```json
{
  "query": "Market research on EV adoption in India by 2030",
  "mode": "full"
}
```

**Response**:
```json
{
  "job_id": "unique-job-identifier",
  "status": "processing",
  "message": "Pipeline started successfully"
}
```

#### GET `/result/{job_id}`
Retrieves the results of a completed research job.

**Response**:
```json
{
  "status": "completed",
  "summary": "Executive summary text...",
  "charts": ["chart1.png", "chart2.png"],
  "report_path": "data/report.pdf",
  "validation_notes": "Critic agent feedback..."
}
```

## 🧪 Testing

Run the test suite to ensure all components are working correctly:

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=backend --cov-report=html tests/

# Run specific test file
pytest tests/test_smoke.py
```

## 🐳 Docker Deployment

### Build and Run with Docker
```bash
# Build the Docker image
docker build -t multi-agent-assistant .

# Run the container
docker run -p 8000:8000 -p 8501:8501 multi-agent-assistant
```

### Docker Compose (Multi-container)
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for detailed instructions.

### Development Workflow
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Code Standards
- Follow PEP 8 style guidelines
- Write comprehensive tests for new features
- Update documentation for API changes
- Ensure all tests pass before submitting PR

## 🔒 Security

### Best Practices
- Never commit API keys or sensitive credentials
- Use environment variables for configuration
- Implement proper input validation and sanitization
- Regularly update dependencies for security patches

### Reporting Security Issues
Please report security vulnerabilities by emailing [security@example.com](mailto:security@example.com) instead of creating public issues.

## 📌 Roadmap

### Phase 1 (Current)
- ✅ Multi-agent pipeline implementation
- ✅ Basic research and summarization
- ✅ PDF report generation
- ✅ Interactive visualizations

### Phase 2 (Next)
- 🔄 Multi-document query support
- 🔄 Agent memory persistence
- 🔄 Advanced chart types and analytics
- 🔄 Real-time collaboration features

### Phase 3 (Future)
- 🚀 CI/CD pipeline with automated testing
- 🚀 Cloud deployment (AWS/GCP/Azure)
- 🚀 Role-based authentication and authorization
- 🚀 API rate limiting and caching
- 🚀 Multi-language support

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Support

### Getting Help
- 📖 **Documentation**: [Read the Docs](https://docs.example.com)
- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/your-username/multi-agent-assistant/issues)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/your-username/multi-agent-assistant/discussions)
- 📧 **Email**: support@example.com

### Community
- 🌟 **Star** this repository if you find it helpful
- 🔄 **Fork** to contribute improvements
- 📢 **Share** with colleagues who might benefit

---

**Built with ❤️ using cutting-edge AI technologies** 