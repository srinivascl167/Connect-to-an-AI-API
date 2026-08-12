# Task API - FastAPI + PostgreSQL + Docker

A simple backend Task Management API built using FastAPI, PostgreSQL, SQLModel, and Docker.

This project was developed as part of the Backend AI Engineering Internship assignment (BE-04: Containerization and PostgreSQL).

## Tech Stack

- Python
- FastAPI
- SQLModel
- PostgreSQL
- Docker
- Docker Compose
- Uvicorn

## Features

- Create tasks
- View all tasks
- View task by ID
- Update tasks
- Delete tasks
- PostgreSQL database storage
- REST API with Swagger documentation
- Docker containerized deployment

## Project Setup

### Install Dependencies

```bash
pip install -r requirements.txt

## AI Triage

The API includes an AI-powered support ticket triage endpoint using Groq LLM.

### Endpoint

POST `/ai/triage`

### Request

```json
{
  "text": "My task API is giving a 500 error when I create a task."
}