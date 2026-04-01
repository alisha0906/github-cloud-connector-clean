# GitHub Cloud Connector

## Overview
This project is a FastAPI-based backend service that integrates with GitHub APIs.

## Features
- Fetch user repositories
- Create new repositories
- Secure authentication using GitHub PAT

## Tech Stack
- FastAPI
- Python
- httpx
- python-dotenv

## Setup Instructions

1. Clone repo
2. Create virtual environment
3. Install dependencies:
   pip install -r requirements.txt

4. Add .env:
   GITHUB_TOKEN=your_token_here

5. Run:
   uvicorn main:app --reload

## API Endpoints

GET /repos → Fetch repositories  
POST /repos → Create repository

## Notes
- Token is stored securely using environment variables
