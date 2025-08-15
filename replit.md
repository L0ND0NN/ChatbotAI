# Overview

A simple Streamlit-based chat application that provides a conversational interface with OpenAI's GPT-4o model. The application maintains chat history within a session and includes comprehensive error handling for common API issues like authentication failures, rate limits, and quota exceeded scenarios.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Streamlit for rapid web app development
- **UI Pattern**: Chat interface with message history display
- **State Management**: Streamlit's session state for maintaining conversation history across interactions

## Backend Architecture
- **API Integration**: Direct integration with OpenAI's Chat Completions API
- **Model Configuration**: Uses GPT-4o model with fixed parameters (temperature: 0.7, max_tokens: 1000)
- **Error Handling**: Categorized error responses for authentication, rate limiting, and quota issues

## Design Patterns
- **Session Management**: Persistent chat history using Streamlit session state
- **Error Recovery**: Graceful degradation with user-friendly error messages
- **Configuration**: Environment-based API key management with fallback defaults

# External Dependencies

## APIs
- **OpenAI API**: Chat Completions endpoint for GPT-4o model interactions
- **Authentication**: API key-based authentication via environment variables

## Libraries
- **streamlit**: Web application framework for the user interface
- **openai**: Official OpenAI Python client library for API interactions

## Environment Configuration
- **OPENAI_API_KEY**: Required environment variable for API authentication