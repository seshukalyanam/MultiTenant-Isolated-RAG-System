# 🚀 MultiTenant RAG System

> **Intelligent Document Retrieval & Conversation Platform for Enterprise**

A sophisticated multi-tenant Retrieval-Augmented Generation (RAG) system that combines Azure Cognitive Search with Azure OpenAI to provide intelligent, context-aware responses from documents while maintaining complete data isolation between users.

---

## 🎯 The Problem & Solution

### The Challenge
Organizations struggle with:
- **Information Silos**: Knowledge scattered across documents with no unified access
- **Manual Search**: Users spend time searching through PDFs manually
- **Lack of Intelligence**: Simple search doesn't understand context or intent
- **Multi-User Complexity**: Supporting multiple users safely without data leakage
- **Conversation Context**: Systems that don't remember previous interactions

### Our Solution
A **Multi-Tenant RAG System** that:
✅ Automatically extracts and indexes document content  
✅ Uses AI to understand user queries in context  
✅ Maintains isolated data per user for enterprise security  
✅ Provides conversational interface with memory  
✅ Scales efficiently with multiple concurrent users  

---

## 💡 What's Built

### Core Features

#### 🔄 **Multi-Tenant Architecture**
- Completely isolated data per user
- User-specific indexes in Azure Cognitive Search
- Independent conversation histories
- Enterprise-grade security and privacy

#### 📄 **Intelligent Document Ingestion**
- PDF parsing and text extraction
- Automatic indexing into Azure Cognitive Search
- Support for multiple documents per user
- Seamless content organization

#### 🧠 **AI-Powered Query Processing**
- Context-aware responses using RAG
- Azure OpenAI integration for natural language understanding
- Exponential backoff retry logic for rate limit handling
- Configurable temperature and token limits

#### 💬 **Conversational Interface**
- Streamlit web UI for easy interaction
- Multi-user support with simultaneous sessions
- Conversation history tracking per user
- One-click chat history clearing

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────┐
│              Streamlit Web Interface                 │
│         (Multi-Tenant UI with Chat History)         │
└──────────────┬──────────────────────────────────────┘
               │
      ┌────────┴────────┐
      │                 │
┌─────▼──────┐   ┌──────▼──────┐
│   Query    │   │   Ingest    │
│  System    │   │   Data      │
└─────┬──────┘   └──────┬──────┘
      │                 │
      │    ┌────────────┘
      │    │
      └────┼──────────────────────┐
           │                      │
    ┌──────▼──────────┐  ┌────────▼─────────┐
    │  Azure Cognitive│  │  Azure OpenAI    │
    │  Search         │  │  (Chat + Tokens) │
    │  (Retrieval)    │  │  (Generation)    │
    └─────────────────┘  └──────────────────┘
           ▲
           │ (User-Specific Indexes)
    ┌──────┴──────────────────────┐
    │  PDFs/Documents per User    │
    └─────────────────────────────┘
```

---

## 📋 Project Structure

```
MultiTenant RAG System/
├── MultiTenant RAG System.py      # Main Streamlit application
├── ingest_data.py                 # PDF ingestion & indexing
├── query_system.py                # Azure search & OpenAI integration
├── requirements.txt               # Project dependencies
├── .env                          # Configuration (not in git)
├── test_embeddings.ipynb         # Testing & validation notebooks
└── Test_embed_2.ipynb
```

---

## 🔧 Tech Stack

| Component | Technology |
|-----------|------------|
| **UI Framework** | Streamlit |
| **Search Engine** | Azure Cognitive Search |
| **LLM Provider** | Azure OpenAI |
| **Document Processing** | PyPDF |
| **HTTP Client** | Requests |
| **Configuration** | Python-Dotenv |

---

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- Azure Subscription with:
  - Azure Cognitive Search resource
  - Azure OpenAI resource
  - Appropriate API keys and endpoints

### Step 1: Clone & Install Dependencies
```bash
git clone https://github.com/yourusername/MultiTenant-RAG-System.git
cd MultiTenant\ RAG\ System
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables
Create a `.env` file in the project root:
```env
# Azure Cognitive Search
SEARCH_ENDPOINT=https://your-search-service.search.windows.net
SEARCH_API_KEY=your-search-api-key

# Azure OpenAI
OPENAI_ENDPOINT=https://your-openai-resource.openai.azure.com/
OPENAI_API_KEY=your-openai-api-key
OPENAI_DEPLOYMENT_NAME=your-deployment-name
```

### Step 3: Run the Application
```bash
streamlit run "MultiTenant RAG System.py"
```

The app will launch at `http://localhost:8501`

---

## 🚀 How to Use

### 1. **Ingest Documents**
```python
from ingest_data import ingest_data

# Ingest a PDF for a specific user
ingest_data("jerry", "path/to/document.pdf")
ingest_data("ravi", "path/to/document.pdf")
```

### 2. **Query the System**
Via the Streamlit UI:
1. Select a user from the dropdown
2. Enter your query in the text box
3. Click "Submit Query"
4. View AI-generated response with context from documents

### 3. **Manage Conversations**
- Chat history is maintained automatically per user
- Clear history with one click
- Switch between users seamlessly

---

## 🔐 Key Architectural Features

### Multi-Tenancy
- **User-Specific Indexes**: Each user has their own Azure Cognitive Search index
- **Isolated Conversations**: Separate session state per user
- **Zero Cross-Contamination**: No data leakage between users
- **Scalable Design**: Easily add new users without refactoring

### Reliability & Performance
- **Retry Logic**: Exponential backoff for Azure OpenAI rate limits
- **Error Handling**: Comprehensive error messages and logging
- **Efficient Chunking**: Top-3 document retrieval balances speed and relevance
- **Token Optimization**: Configurable max_tokens to control costs

### Security
- **API Keys in .env**: Credentials never committed to version control
- **Environment Variable Loading**: Secure credential management
- **No Plain Text Passwords**: All sensitive data externalized

---

## 📊 Data Flow

```
User Query
    ↓
[Query Validation & Context Building]
    ↓
[Azure Cognitive Search - Retrieve Top-3 Relevant Documents]
    ↓
[Context Preparation - Combine with User Query]
    ↓
[Azure OpenAI - Generate Response]
    ↓
[Response Streaming to User Interface]
    ↓
[Conversation History Updated]
```

---

## 🛠️ API Integration Details

### Azure Cognitive Search
- **Endpoint**: `/indexes/{user}-index/docs/search`
- **Query Type**: Full-text search
- **Results**: Top-3 documents by relevance
- **Fields**: Extracted content from PDFs

### Azure OpenAI
- **API Version**: 2024-03-01-preview
- **Model Type**: Chat Completion
- **Features**:
  - Conversation history support
  - Adjustable temperature (0.7 default)
  - Token limit management
  - Rate limit handling

---

## 📈 Use Cases

### 1. **Enterprise Knowledge Base**
Employees query company policies, procedures, and documentation
- HR policies
- Technical documentation
- Product information

### 2. **Customer Support**
Support agents query knowledge base for instant answers
- FAQ databases
- Troubleshooting guides
- Product specifications

### 3. **Legal & Compliance**
Lawyers and compliance officers search contracts and regulations
- Contract analysis
- Regulatory compliance
- Legal precedents

### 4. **Research & Academia**
Students and researchers access academic papers with context
- Paper analysis
- Literature review
- Citation support

---

## 🚀 Future Enhancements

- [ ] Advanced filtering by document type or date range
- [ ] Real-time document indexing with webhooks
- [ ] Vector embeddings with Azure Cognitive Search
- [ ] Multi-language support
- [ ] Analytics dashboard for usage metrics
- [ ] Export conversations to PDF/CSV
- [ ] Role-based access control (RBAC)
- [ ] Document version control
- [ ] Cost tracking and optimization

---

## 🐛 Troubleshooting

### Issue: "Index not found"
**Solution**: Ensure the user index exists and matches the naming convention `{user}-index`

### Issue: "Rate limit (429) errors"
**Solution**: The system includes exponential backoff retry logic. If still occurring:
- Check Azure OpenAI quotas
- Reduce `max_tokens` in query_system.py
- Implement request throttling

### Issue: "PDF parsing fails"
**Solution**: Ensure PDFs are text-extractable and not scanned images

### Issue: "Azure credentials not found"
**Solution**: Verify `.env` file exists and contains all required keys

---

## 📝 Configuration Options

Edit these values in the code for custom behavior:

```python
# query_system.py
max_tokens = 100              # Response length
temperature = 0.7            # Creativity (0.0-1.0)
top_results = 3              # Documents to retrieve

# Retry logic
retries = 3                   # Number of attempts
backoff_factor = 5            # Base wait time (seconds)
```

---

## 📄 License

MIT License - See LICENSE file for details

---

## 👥 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📞 Support

- 📧 **Issues**: Open a GitHub issue
- 💬 **Discussions**: Use GitHub Discussions
- 📖 **Documentation**: Check the wiki

---

## 🎓 Learning Resources

- [Azure Cognitive Search Documentation](https://learn.microsoft.com/en-us/azure/search/)
- [Azure OpenAI API Reference](https://learn.microsoft.com/en-us/azure/ai-services/openai/reference)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [RAG Architecture Patterns](https://python.langchain.com/docs/modules/data_connection/)

---

**Built with ❤️ for Enterprise Intelligence**

