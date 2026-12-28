# Python AI Learning Lab

A collection of small Python examples for learning how to connect language
models to prompts, web pages, tools, chat interfaces, and conversation history.
The examples use the Gemini API through its OpenAI-compatible endpoint.

## Get started

### 1. Set up Python and install dependencies

Python 3.10 or newer is recommended. In PowerShell, from the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install gradio openai python-dotenv requests beautifulsoup4 langchain langchain-core langchain-openai langchain-google-genai langchain-groq
```

The PDF RAG demo has additional dependencies. Install them in the same
environment before running it:

```powershell
python -m pip install langchain-community langchain-text-splitters langchain-huggingface langchain-chroma pypdf sentence-transformers
python pdf_chat.py
```

### 2. Add your API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Keep the real key private. `.env` is ignored by Git. The VS Code workspace is
configured to load `.env` in its terminals; the examples that call the model
also use `python-dotenv` to load it when run directly.

### 3. Run an app

```powershell
python app.py
```

This opens the website summarizer. To run the shop assistant instead:

```powershell
python app_agent.py
```

Both Gradio apps use `share=True`, which creates a temporary public URL while
the app is running. Anyone who has that URL can use the app and trigger model
requests with your API key. Don't enter private content into a public demo, and
stop the process when you are finished.

## What's in the repository?

| File | What it demonstrates |
| --- | --- |
| `first_app.py` | A minimal chat-completions request with system and user messages. |
| `scraper.py` | Fetching a web page with `requests` and extracting readable text with Beautiful Soup. |
| `summarizer.py` | Calling a model directly, choosing a writing style, and summarizing either pasted text or fetched page content. |
| `app.py` | A Gradio Blocks interface for the website summarizer, with sample text, style choices, and custom CSS. |
| `summarizer_langchain.py` | Connecting a prompt, chat model, and string output parser into a LangChain chain. |
| `memory_demo.py` | Supplying prior human and AI messages to a prompt using `MessagesPlaceholder`. |
| `agent.py` | Defining a Python price lookup as a model-callable function tool. |
| `app_agent.py` | A Gradio chat UI for the shop assistant, with suggested questions and a message history. |
| `sing_tool.py` | A LangChain agent with one weather tool, showing how typed Python functions become callable tools. |
| `mult_tool.py` | A LangChain agent with weather, location, population, and time tools, plus a trace of tool calls and results. |
| `pdf_chat.py` | A PDF question-answering demo that loads pages, chunks text, embeds chunks, retrieves relevant context, and asks a model to answer with page references. |

## Concepts, step by step

### Chat completions and prompts

`first_app.py` sends messages with `system` and `user` roles to a model using
the OpenAI Python client. The client is configured with Google's OpenAI-
compatible Gemini endpoint, so the same client interface can be used with a
different compatible provider by changing its endpoint and credentials.

### Fetching and extracting web pages

`scraper.py` requests a URL, parses its HTML, removes common page chrome such
as navigation and footer elements, and returns the page title and remaining
text. `summarizer.py` reuses this function when its input looks like a URL;
otherwise it sends the pasted text to the model. Web pages vary, so extraction
quality depends on the site.

### Direct model calls and system instructions

`summarizer.py` uses a system message to guide the summary, then appends one of
four selected style instructions: Friendly, Snarky, Explain like I'm 5, or
Professional. The Gradio interface passes the selected style along with the
source. This illustrates how prompt instructions can shape tone without
changing the underlying model.

### Gradio Blocks and event callbacks

`app.py` builds a page from Gradio components rather than using a one-line
interface. Sample buttons populate a text box, and the Summarize button or
Enter key calls the summarizer. The CSS customizes the layout and parrot-green
theme.

`app_agent.py` uses the same Blocks pattern for a chat window. Its sample
questions fill the composer, and its callback appends user and assistant
messages to the displayed chat history. The current `agent()` function only
receives the latest user message, however, so earlier turns are displayed but
are not yet included in the model's context.

### LangChain prompt-to-model chains

`summarizer_langchain.py` creates a prompt template, connects it to a
`ChatOpenAI` model wrapper, and converts the model response to a string with
`StrOutputParser`. The `|` operator composes these steps into a chain, which is
then invoked with the extracted website content.

### Conversation history and memory

`memory_demo.py` places a `MessagesPlaceholder` in a prompt and supplies a
human/AI message pair as history. This shows that a model can answer a follow-up
based on earlier messages when the application sends that history again. The
example stores history in a Python list for that one run; it is not persistent
memory or a database.

### PDF question answering and RAG

`pdf_chat.py` uses `PyPDFLoader` from `langchain-community` to extract PDF
pages, then splits them into overlapping chunks. `HuggingFaceEmbeddings`
converts chunks into vectors, and Chroma stores those vectors for similarity
search. When a question arrives, the app retrieves the four closest chunks and
sends only that context to the model. This pattern is called retrieval-
augmented generation (RAG). The prompt asks for page citations, and Gradio
provides a PDF upload and chat interface.

### Function tools and agents

`agent.py` describes `get_price` to the model with a JSON tool schema. When the
model requests the tool, Python looks up the item in the local `PRICES`
dictionary, sends the result back to the model, and returns its final reply.
The catalog is only sample data in code; add or connect a real inventory source
before using this as a store assistant.

`sing_tool.py` and `mult_tool.py` show the same idea using LangChain's
`create_agent`: type annotations and docstrings describe Python functions the
model may call. The multiple-tool example prints each tool call and result to
make the agent loop visible. Its weather, location, population, and time data
are hard-coded teaching examples, not live services.

The examples in `first_app.py`, `memory_demo.py`, `summarizer_langchain.py`,
`sing_tool.py`, and `mult_tool.py` make live model requests when run. `agent.py`
runs its sample questions only when launched directly with `python agent.py`;
importing it from the Gradio app does not run those examples. The LangChain
agents select a provider near the top of each file; install the matching
provider integration and set its API key in `.env` before switching providers.

## Notes

- The model name and API endpoint are set in the Python examples. Update them
  there if your Gemini account uses a different available model.
- The standalone demos are learning examples, not a production service. They
  do not include authentication, rate limiting, durable chat storage, or a
  managed product catalog.
- `.gradio/` contains local Gradio runtime data and is intentionally excluded
  from Git.
