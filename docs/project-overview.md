# Project Overview — Enterprise Agentic RAG Platform

## 1. What problem does this project solve?

This project helps employees retrieve the information they require within seconds or minutes instead of manually searching through thousands of documents and reading them one by one.

It also allows employees to conduct research, analyse company data and automate repetitive tasks using AI agents. This helps companies save time, improve productivity and make better decisions based on available information.

## 2. Who will use this application?

This application will primarily be used by company employees across different departments.

- HR teams can retrieve employee policies and company guidelines.
- Finance teams can analyse financial reports and spreadsheets.
- Technical teams can search internal documentation.
- Managers can generate reports and analyse business performance.
- Administrators can manage users, documents and access permissions.

## 3. Why is a normal LLM chatbot insufficient?

A normal LLM chatbot does not automatically have access to a company's private documents and internal databases.

If asked about internal company information without the required context, it might hallucinate, make assumptions or provide incorrect answers.

A normal chatbot also lacks built-in mechanisms for reliable source citations, company-specific access permissions and controlled task automation.

Our application solves these problems by retrieving relevant information from authorised company data sources before generating an answer.

## 4. What is the difference between RAG and Agentic RAG?

Traditional RAG (Retrieval-Augmented Generation) follows a predefined pipeline where the system retrieves relevant information from a knowledge base and provides it to an LLM to generate an answer.

Agentic RAG is a more advanced approach where an AI agent can decide how to retrieve information, which tools to use and whether additional information is required.

It can plan queries, search multiple data sources, evaluate retrieved information and retry within defined limits if the available information is insufficient.

Traditional RAG follows a predefined workflow, whereas Agentic RAG can dynamically adapt its workflow depending on the complexity of the user's request.

## 5. What makes this application enterprise-grade?

An enterprise-grade application is designed to be secure, reliable, scalable and maintainable for real-world business usage.

Our application will include:

- **Authentication:** Secure registration and login for employees.
- **Role-based access control:** Different permissions for administrators, editors and viewers.
- **Multi-tenancy:** Separate workspaces to prevent unauthorised access to another organisation's data.
- **Document-level permissions:** Employees can only access documents they are authorised to view.
- **Source citations:** Answers include references to the original documents.
- **Human-in-the-loop:** Sensitive automated actions require human approval before execution.
- **Security:** Protection against prompt injection, unauthorised access and unsafe database queries.
- **Scalability:** Background workers, caching and efficient document processing.
- **Observability:** Monitoring API requests, errors, latency, token usage and costs.
- **Evaluation:** Measuring retrieval accuracy, answer quality and agent performance.
- **Deployment:** Containerisation, automated testing and cloud deployment.

These features are intended to make the application suitable for real-world business environments rather than just a basic AI demonstration.

## 6. What are the four agents responsible for?

### Research Agent

The Research Agent is responsible for conducting research using internal company documents and external web sources.

It plans the research, collects relevant information, evaluates whether sufficient information is available and generates a structured report with citations.

### Data Analyst Agent

The Data Analyst Agent is responsible for analysing structured company data.

It understands database schemas, generates safe SQL queries, retrieves relevant data and presents the results through tables, charts and summaries.

It uses read-only database permissions to prevent unauthorised modifications.

### Automation Agent

The Automation Agent is responsible for automating repetitive business tasks, such as creating tasks and drafting emails.

Before executing an action, it requests human approval. This prevents the AI from performing unauthorised or unwanted actions.

### Supervisor Agent

The Supervisor Agent is responsible for managing and coordinating the other agents.

It understands the user's request, determines which agent or retrieval workflow is required, delegates tasks and combines the results into a final response.

If a request requires multiple agents, the Supervisor Agent coordinates them.

## 7. What will the finished product look like?

The finished product will be a full-stack, web-based enterprise AI platform where employees can securely access company knowledge, analyse data and automate tasks.

The platform will include:

- **Login and workspace management:** Secure access to company workspaces.
- **Document Management:** Upload, manage and process PDF, DOCX, CSV and Excel files.
- **Knowledge Assistant:** Ask questions about company documents and receive answers with citations.
- **Research Assistant:** Generate detailed research reports using internal and external sources.
- **Data Analysis:** Ask business-related questions and receive tables, charts and insights.
- **Agent Workflow Dashboard:** Monitor agent execution, tool calls and workflow progress.
- **Approval System:** Approve or reject actions requested by AI agents.
- **Administration and Monitoring:** Manage permissions, monitor performance and track AI usage and costs.

The final goal is to build a secure and intelligent platform that combines company knowledge retrieval, autonomous AI agents, data analysis and business automation into a single application.