# 🤖 Agentic AI-Powered Adaptive Customer Support System

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/your-repo/customer-agent-rl/graphs/commit-activity)

A sophisticated text-based AI customer support agent that leverages **Retrieval-Augmented Generation (RAG)** with **LangChain** and implements a **reinforcement learning loop** to continuously improve responses based on user feedback.

## 🚀 Features

- **🔍 Retrieval-Augmented Generation**: Uses LangChain with local vector databases for contextual responses
- **🧠 Reinforcement Learning**: Adapts response strategies based on user feedback using multi-armed bandit approach
- **📚 Local Document Processing**: Ingests PDFs, text files, and Markdown from your knowledge base
- **🎯 Multiple Response Strategies**: Formal, casual, detailed, and concise response styles that adapt over time
- **💬 Rich CLI Interface**: Beautiful terminal-based chat with progress indicators and feedback collection
- **🔒 Privacy-First**: Runs completely locally without requiring external API keys
- **📊 Performance Analytics**: Tracks learning progress and strategy effectiveness
- **🔧 Highly Configurable**: YAML-based configuration for all system parameters

## 🏗️ Project Structure

```
customer_agent_rl/
│
├── docs/                          # 📁 Knowledge base documents (place your files here)
│   ├── faq.txt                   # Sample FAQ document
│   ├── company_policies.md       # Sample company policies
│   └── product_manuals/          
│       └── productA_manual.md    # Sample product manual
│
├── src/                          # 🐍 Core Python modules
│   ├── __init__.py              # Package initialization
│   ├── ingest_docs.py           # Document ingestion into vector DB
│   ├── rag_pipeline.py          # RAG setup with LangChain
│   ├── agent.py                 # Customer support agent + RL logic
│   ├── reward_model.py          # Reward signals and feedback storage
│   └── cli_interface.py         # Terminal-based chat interface
│
├── requirements.txt              # 📦 Python dependencies
├── config.yaml                   # ⚙️ Configuration parameters
└── README.md                     # 📖 This file
```

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| **RAG Framework** | LangChain | Document retrieval and response generation |
| **Vector Database** | ChromaDB / FAISS | Local document embedding storage |
| **Embeddings** | sentence-transformers | Text to vector conversion |
| **Language Model** | HuggingFace Transformers | Local response generation |
| **RL Algorithm** | Multi-Armed Bandit | Strategy selection and adaptation |
| **CLI Interface** | Rich + Click | Beautiful terminal experience |
| **Data Storage** | SQLite | Feedback and performance tracking |

## 📥 Installation

### Prerequisites

- **Python 3.10+** (recommended: 3.11)
- **8GB+ RAM** (for local language models)
- **2GB+ free disk space**

### Step 1: Clone and Setup

```bash
# Clone the repository
git clone <repository-url>
cd customer_agent_rl

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
# Install all requirements
pip install -r requirements.txt

# Note: First run will download models (~500MB-1GB)
# This is normal and happens automatically
```

### Step 3: Configure Settings (Optional)

Edit `config.yaml` to customize your setup:

```yaml
# Key settings you might want to modify:
document_processing:
  chunk_size: 500                    # Adjust for your documents
  chunk_overlap: 50                  # Overlap between chunks
  
embeddings:
  model_name: "sentence-transformers/all-MiniLM-L6-v2"  # Fast, good quality
  
rl:
  learning_rate: 0.1                 # How quickly the system adapts
  
cli:
  max_history: 10                    # Conversation memory length
```

## 📚 Document Preparation

### Supported File Types
- **Text files**: `.txt`
- **PDF documents**: `.pdf`
- **Markdown files**: `.md`
- **Word documents**: `.docx`

### Recommended Document Organization

```
docs/
├── faq.txt                    # Frequently asked questions
├── company_policies.pdf       # Internal policies and procedures
├── product_manuals/          
│   ├── productA_manual.pdf   # Product-specific documentation
│   └── productB_guide.md     # Additional product guides
├── troubleshooting/
│   └── common_issues.txt     # Technical support content
└── legal/
    └── terms_of_service.pdf  # Legal documents
```

### Document Naming Conventions

| Document Type | Recommended Naming | Example |
|---------------|-------------------|---------|
| FAQ | `faq.txt` or `frequently_asked_questions.md` | `customer_faq.txt` |
| Policies | `*_policy.pdf` or `*_policies.md` | `refund_policy.pdf` |
| Manuals | `*_manual.pdf` or `*_guide.md` | `user_manual.pdf` |
| Troubleshooting | `*_troubleshooting.txt` | `technical_troubleshooting.md` |

### Document Quality Tips

✅ **Best Practices:**
- Use clear headings and structure
- Include specific keywords customers might search for
- Keep sections focused and concise
- Add examples and step-by-step instructions
- Update documents regularly

❌ **Avoid:**
- Very long documents without structure
- Duplicate information across files
- Outdated or inconsistent information
- Documents with only images (text extraction needed)

## 🚀 Getting Started

### Step 1: Prepare Your Documents

1. Place your company documents in the `docs/` folder
2. Organize them using the recommended structure above
3. Ensure documents contain the information customers typically ask about

### Step 2: Ingest Documents

```bash
# Run document ingestion to create searchable vector database
python ingest.py

# Expected output:
# > Loading documents from docs/...
# > Created 42 chunks from 3 documents
# > Vector store created and persisted
# > Document ingestion completed successfully!
```

### Step 3: Start the AI Agent

```bash
# Launch the interactive chat interface
python run_agent.py

# You'll see:
# > Initializing AI Agent...
# > ✓ Agent initialized successfully!
# > Welcome to AI Customer Support!
```

### Step 4: Test and Provide Feedback

```
You: How do I reset my password?

Agent: To reset your password, you can click the "Forgot Password" link 
on the login page. Enter your email address and we'll send you 
instructions to create a new password. The reset link expires after 24 hours.

Feedback (good/bad/skip): good
✓ Thank you for your feedback!
```

## 💡 How the Reinforcement Learning Works

### Multi-Armed Bandit Approach

The system treats different response strategies as "arms" of a multi-armed bandit:

1. **Strategy Selection**: Before each response, the system chooses between strategies:
   - **Formal**: Professional, structured responses
   - **Casual**: Friendly, conversational tone  
   - **Detailed**: Comprehensive explanations
   - **Concise**: Brief, to-the-point answers

2. **User Feedback**: After each response, you provide feedback:
   - `good` → +1.0 reward for the strategy used
   - `bad` → -1.0 reward for the strategy used
   - `skip` → 0.0 reward (no learning)

3. **Strategy Adaptation**: The system updates strategy weights:
   - Successful strategies become more likely to be selected
   - Unsuccessful strategies become less likely
   - Epsilon-greedy selection balances exploitation vs exploration

### Learning Progress Example

```
Initial State:  [Formal: 1.0, Casual: 1.0, Detailed: 1.0, Concise: 1.0]
After 50 interactions: [Formal: 1.2, Casual: 0.8, Detailed: 1.3, Concise: 0.9]
```

This shows the system learned that customers prefer formal and detailed responses for this use case.

## 🎮 Using the CLI Interface

### Basic Commands

| Command | Description | Example |
|---------|-------------|---------|
| `help` | Show available commands | `help` |
| `status` | Display system status | `status` |
| `history` | Show conversation history | `history` |
| `stats` | Show learning statistics | `stats` |
| `reset` | Clear conversation history | `reset` |
| `export` | Export session data | `export` |
| `quit` | Exit the application | `quit` |

### Advanced Usage

```bash
# Run with debug logging
python run_agent.py --debug

# Use custom configuration file
python run_agent.py --config my_config.yaml

# Alternative: Run using Python module syntax
python -m src.cli_interface --help
```

### Example Session

```
🤖 AI Customer Support System
════════════════════════════════════════

System Status:
┌─────────────┬─────────┬─────────────────────┐
│ Component   │ Status  │ Details             │
├─────────────┼─────────┼─────────────────────┤
│ RAG Pipeline│ ✓ Ready │ Documents: 1,234    │
│ RL Model    │ ✓ Ready │ Feedback: 156       │
│ Session     │ ✓ Active│ ID: 20241028...     │
└─────────────┴─────────┴─────────────────────┘

You: What's your refund policy?

Agent: We offer full refunds within 30 days of purchase. After 30 days, 
refunds are considered on a case-by-case basis. To request a refund, 
please contact our support team at support@company.com with your order 
details.

(Strategy: formal, Sources: 2, Time: 0.43s)
Feedback (good/bad/skip): good
✓ Thank you for your feedback!

You: stats

Learning Statistics:
┌─────────────────────┬───────┐
│ Metric              │ Value │
├─────────────────────┼───────┤
│ Total Interactions  │ 23    │
│ Positive Feedback   │ 18    │
│ Negative Feedback   │ 3     │
│ Average Reward      │ 0.65  │
│ Recent Average      │ 0.80  │
└─────────────────────┴───────┘

Strategy Performance:
┌──────────┬────────┐
│ Strategy │ Weight │
├──────────┼────────┤
│ formal   │ 1.234  │
│ casual   │ 0.876  │
│ detailed │ 1.456  │
│ concise  │ 0.923  │
└──────────┴────────┘
```

## 📊 Monitoring and Analytics

### Performance Metrics

The system tracks several key metrics:

- **Response Accuracy**: Measured by positive vs negative feedback
- **Strategy Effectiveness**: Which response styles work best
- **Learning Progress**: How quickly the system adapts
- **Source Utilization**: How well documents are being used

### Exporting Data

```bash
# Export session data
You: export
✓ Session data exported to: session_20241028_143022.json

# Export all feedback data
python -c "from src.reward_model import RewardModel; RewardModel().export_feedback_data('all_feedback.json')"
```

## 🔧 Configuration Reference

### Document Processing

```yaml
document_processing:
  chunk_size: 500                    # Characters per chunk
  chunk_overlap: 50                  # Overlap between chunks  
  supported_formats: [".txt", ".pdf", ".md", ".docx"]
  docs_folder: "./docs"              # Path to documents
```

### Embeddings

```yaml
embeddings:
  model_name: "sentence-transformers/all-MiniLM-L6-v2"
  device: "cpu"                      # Options: cpu, cuda
  cache_folder: "./models"           # Local model storage
```

### Vector Database

```yaml
vector_db:
  type: "chroma"                     # Options: chroma, faiss
  persist_directory: "./vector_db"   # Storage path
  collection_name: "customer_support_docs"
```

### RAG Pipeline

```yaml
rag:
  retrieval_top_k: 3                 # Relevant chunks to retrieve
  similarity_threshold: 0.5          # Minimum similarity score
  max_context_length: 2000           # Max context for LLM
```

### Language Model

```yaml
llm:
  model_name: "microsoft/DialoGPT-medium"  # Local model
  max_length: 512                    # Maximum response length
  temperature: 0.7                   # Response creativity
  device: "cpu"                      # Options: cpu, cuda
```

### Reinforcement Learning

```yaml
rl:
  feedback_db_path: "./feedback.db"  # SQLite database path
  learning_rate: 0.1                 # RL learning rate
  initial_weight: 1.0                # Initial strategy weight
  decay_factor: 0.95                 # Weight decay for negative feedback
```

## 🐛 Troubleshooting

### Common Issues

**Problem**: `ModuleNotFoundError` when running scripts
```bash
# Solution: Ensure you're in the project root and virtual environment is activated
cd customer_agent_rl
source venv/bin/activate  # or venv\Scripts\activate on Windows
python src/ingest_docs.py
```

**Problem**: "Vector store not found" error
```bash
# Solution: Run document ingestion first
python src/ingest_docs.py
```

**Problem**: Slow performance or memory errors
```bash
# Solutions:
# 1. Reduce chunk size in config.yaml
# 2. Use fewer documents initially
# 3. Ensure sufficient RAM (8GB+ recommended)
# 4. Close other memory-intensive applications
```

**Problem**: No documents found during ingestion
```bash
# Solutions:
# 1. Verify documents are in the docs/ folder
# 2. Check file extensions are supported (.txt, .pdf, .md, .docx)
# 3. Ensure files aren't empty or corrupted
```

### Getting Help

1. **Check Logs**: Run with `--debug` flag for detailed logging
2. **Test Components**: Each module has a test mode (`python src/module.py`)
3. **Community Support**: [GitHub Issues](https://github.com/your-repo/issues)
4. **Documentation**: Additional help at [docs.company.com](https://docs.company.com)

## 🚀 Advanced Usage

### Custom Model Configuration

```yaml
# Use a more powerful local model (requires more resources)
llm:
  model_name: "microsoft/DialoGPT-large"
  max_length: 1024
  temperature: 0.6
  device: "cuda"  # If you have GPU support

# Or use a different embedding model
embeddings:
  model_name: "sentence-transformers/all-mpnet-base-v2"  # Higher quality
```

### API Integration

Each module can be used programmatically:

```python
from src.agent import CustomerSupportAgent

# Initialize agent
agent = CustomerSupportAgent("config.yaml")

# Process query
result = agent.process_query("How do I reset my password?")
print(result['response'])

# Record feedback  
feedback_result = agent.record_feedback("good")
print(f"Feedback recorded: {feedback_result}")
```

### Batch Processing

```python
from src.rag_pipeline import RAGPipeline

# Process multiple queries
pipeline = RAGPipeline()
queries = ["How to reset password?", "What is refund policy?", "Technical support contact?"]

for query in queries:
    result = pipeline.query(query)
    print(f"Q: {query}")
    print(f"A: {result['response']}\n")
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Development Setup

```bash
# Clone repository
git clone <repository-url>
cd customer_agent_rl

# Install development dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/

# Run linting
black src/
flake8 src/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LangChain**: For the excellent RAG framework
- **HuggingFace**: For open-source models and transformers
- **ChromaDB**: For the vector database solution
- **Rich**: For the beautiful CLI interface
- **sentence-transformers**: For efficient text embeddings

---

## 🎯 Next Steps

After setup, consider these enhancements:

1. **📈 Monitor Performance**: Track response quality and adjust strategies
2. **📚 Expand Knowledge Base**: Add more company-specific documents  
3. **🎨 Customize Strategies**: Modify response adaptation logic
4. **🔗 Add Integrations**: Connect to existing customer support tools
5. **📊 Advanced Analytics**: Implement more sophisticated feedback analysis
6. **🌐 Web Interface**: Build a web-based version for wider deployment

---

## 📁 Final Project Structure

After setup, your project structure will look like this:

```
customer_agent_rl/
│
├── docs/                          # 📚 Your knowledge base documents
│   ├── faq.txt                   # Sample FAQ document
│   ├── company_policies.md       # Sample company policies  
│   └── product_manuals/
│       └── productA_manual.md    # Sample product manual
│
├── src/                          # 🐍 Core Python modules
│   ├── __init__.py              # Package initialization
│   ├── ingest_docs.py           # Document ingestion into vector DB
│   ├── rag_pipeline.py          # RAG setup with LangChain
│   ├── agent.py                 # Customer support agent + RL logic
│   ├── reward_model.py          # Reward signals and feedback storage
│   └── cli_interface.py         # Terminal-based chat interface
│
├── vector_db/                    # 🗄️ Generated vector database
│   └── (ChromaDB files)
│
├── models/                       # 🤖 Downloaded AI models cache
│   └── (HuggingFace model files)
│
├── feedback.db                   # 💾 SQLite database for RL feedback
├── requirements.txt              # 📦 Python dependencies
├── config.yaml                   # ⚙️ Configuration parameters
├── run_agent.py                  # 🎮 Convenient launcher for chat
├── ingest.py                     # 📥 Convenient launcher for ingestion
└── README.md                     # 📖 This documentation
```

## ✅ Verification Checklist

Before using the system, verify:

- [ ] All dependencies installed: `pip install -r requirements.txt`
- [ ] Documents placed in `docs/` folder  
- [ ] Document ingestion completed: `python ingest.py`
- [ ] Agent starts successfully: `python run_agent.py --help`

## 🚀 Quick Start Summary

1. **Install**: `pip install -r requirements.txt`
2. **Add Documents**: Place your files in `docs/`
3. **Ingest**: `python ingest.py`
4. **Run**: `python run_agent.py`
5. **Chat & Learn**: Ask questions, provide feedback, watch it improve!

---

**🚀 Ready to transform your customer support with AI?**

Your intelligent, adaptive customer support system is ready to go! 

For questions and support, reach out to our community or check the documentation.
