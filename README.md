# LangGraph Simple Chatbot

A conversational AI chatbot built with LangGraph, LangChain, and OpenRouter API, integrated with external tools like Arxiv and Wikipedia for enhanced responses.

## Project Overview

This project demonstrates how to create a sophisticated chatbot using LangGraph, a powerful framework for building stateful, multi-actor applications with language models. The chatbot can leverage external tools to fetch real-time information and provide comprehensive answers to user queries.

## Key Features

- **LangGraph Integration**: Utilizes LangGraph for creating stateful conversational agents
- **External Tool Usage**: Integrates Arxiv and Wikipedia APIs to fetch and process information
- **OpenRouter API**: Connects to various language models via OpenRouter
- **State Management**: Implements proper state handling using TypedDict and Annotated types
- **Conditional Routing**: Dynamically routes between chatbot responses and tool usage
- **Environment Configuration**: Secure API key management using python-dotenv

## Technologies & Libraries

- **Python 3.13+**
- **LangGraph** - Core framework for building the chatbot workflow
- **LangChain** - Toolkit for building applications with language models
- **LangChain OpenAI** - Integration with OpenAI-compatible APIs
- **LangChain Community** - Community-contributed tools and utilities
- **Streamlit** - Web framework for potential UI deployment
- **Python-dotenv** - Environment variable management
- **Arxiv API Wrapper** - Access to scientific research papers
- **Wikipedia API Wrapper** - Access to Wikipedia content

## Learning Highlights

This project serves as a comprehensive learning resource for several key concepts in modern AI development:

### 1. LangGraph Fundamentals
- **StateGraph**: Understanding how to build a graph-based workflow
- **Nodes**: Creating functions that process state and return updates
- **Edges**: Defining the flow between different nodes in the graph
- **Compilation**: Turning the graph definition into an executable application
- **START and END**: Special nodes that define the entry and exit points of the workflow

### 2. State Management
- **TypedDict**: Creating structured state definitions with clear type hints
- **Annotated Types**: Using `Annotated[list, add_messages]` to define how state should be updated
- **State Persistence**: Understanding how state is maintained across conversation turns

### 3. Language Model Integration
- **OpenRouter API**: Connecting to various LLM providers through a unified interface
- **Model Configuration**: Setting up API keys, base URLs, and model selection
- **LLM Invocation**: Using the LLM to process messages and generate responses

### 4. Tool Integration
- **Tool Wrappers**: Using LangChain's pre-built wrappers for Arxiv and Wikipedia APIs
- **Tool Binding**: Attaching tools to the LLM for use during conversations
- **Tool Node**: Creating a dedicated node in the graph to handle tool execution
- **Conditional Routing**: Implementing `tools_condition` to decide when to use tools vs. generate responses

### 5. Conversational AI Patterns
- **Message Handling**: Working with different types of messages (HumanMessage, AIMessage)
- **Conversation Flow**: Designing natural back-and-forth interactions
- **Streaming Responses**: Implementing streaming for real-time response generation

### 6. Project Structure & Dependencies
- **pyproject.toml**: Modern Python project configuration with proper dependency management
- **requirements.txt**: Traditional dependency listing for compatibility
- **Environment Variables**: Secure management of API keys and sensitive information

### 7. Development Workflow
- **Python Scripts**: Structuring code in reusable modules for production use
- **API Integration**: Working with external APIs and handling responses

## Project Structure

```
Langgraph_Simple_Chatbot/
├── main.py              # Main chatbot implementation with tool integration
├── requirements.txt     # Python dependencies
├── pyproject.toml       # Project configuration and dependencies
├── .python-version     # Python version specification
├── .gitignore          # Git ignore rules
├── README.md           # Project documentation
└── uv.lock             # Lock file for uv dependency manager
```

## Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Langgraph_Simple_Chatbot
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   # or
   pip install .
   ```

4. **Set up environment variables**:
   Create a `.env` file in the project root with your OpenRouter API key:
   ```
   OPENROUTER_API_KEY=your_api_key_here
   ```

## Usage

1. **Run the chatbot**:
   ```bash
   python main.py
   ```

2. **Interact with the chatbot**:
   The chatbot will prompt you for input. You can ask questions like:
   - "Hi there! Can you tell me about the latest research on quantum computing?"
   - "What do you know about artificial intelligence?"
   - "Search for recent papers on machine learning."

3. **Chatbot Features**:
   - The chatbot will automatically use Arxiv and Wikipedia tools when relevant
   - Responses are streamed in real-time
   - The conversation state is maintained throughout the session

## Code Organization

### main.py
The main implementation file contains:
- LangGraph setup and configuration
- Tool integration (Arxiv and Wikipedia)
- State definition and management
- Graph compilation and execution
- Example usage and demonstration

### Key Components in main.py:
- **LLM Configuration**: Sets up ChatOpenAI with OpenRouter API
- **Tool Setup**: Initializes Arxiv and Wikipedia API wrappers
- **State Definition**: Defines the conversation state using TypedDict
- **Graph Builder**: Creates the StateGraph and adds nodes/edges
- **Tool Integration**: Binds tools to the LLM and sets up conditional routing
- **Execution**: Demonstrates how to stream messages through the graph

## Environment Variables

- **OPENROUTER_API_KEY**: Your API key for accessing OpenRouter services
  - Get your API key from [OpenRouter](https://openrouter.ai/keys)

## Key Learning Takeaways

1. **Graph-Based Workflows**: LangGraph enables complex, multi-step conversational flows
2. **Tool-Augmented AI**: Extending LLM capabilities with external APIs
3. **Stateful Conversations**: Maintaining context and state across interactions
4. **Type Safety**: Using Python's typing system for robust code
5. **Modular Design**: Separating concerns between different components
6. **API Integration**: Working with external services and handling responses
7. **Modern Python Practices**: Using pyproject.toml for dependency management

## Future Enhancements

- Add more tools (weather, news, calculators, etc.)
- Implement a web interface using Streamlit
- Add conversation persistence and history
- Implement user authentication and personalization
- Add error handling and retry mechanisms for API calls
- Create a more sophisticated prompt engineering approach
- Add unit tests and integration tests
- Implement logging and monitoring

## Contributing

This project is designed as a learning resource. Feel free to experiment with different models, tools, and configurations to deepen your understanding of LangGraph and conversational AI.

## License

This project is open source and available under the [MIT License](LICENSE).
