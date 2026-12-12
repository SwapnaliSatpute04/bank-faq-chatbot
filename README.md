Bank FAQ Chatbot (Project 1)

A command-line chatbot for common bank questions, built in Python with the Gemini API.

Problem

Bank customers ask the same questions again and again: how to block a card, UPI limits, loan basics. Answering them by hand is slow. A chatbot can handle these questions, but it must stay inside banking, be safe, and never give wrong information.

Solution

A Python chatbot that:

Has a role and rules through a system prompt: polite, short answers, banking questions only, never asks for PIN, card number or OTP
Remembers the conversation by keeping the chat history, so a follow-up like "How long will it take?" is understood
Handles errors (rate limit, busy server, no internet) with friendly messages instead of crashing
Tracks token usage after every answer, because the full history is sent each turn and cost grows
Uses a low temperature (0.2) so answers are consistent
Keeps the API key safe in a .env file that is not uploaded to Git
Tech stack

Python, Gemini API (google-genai), python-dotenv
