# YouTube Summarizer & Q&A Telegram Bot

## Overview

This project is a Telegram bot that summarizes YouTube videos and
answers questions based strictly on the video transcript. It supports
both English and Hindi, prevents hallucinations, and handles errors
gracefully.

The bot uses:

-   YouTube Transcript API to fetch video captions
-   OpenRouter LLM API to generate summaries and answers
-   Telegram Bot API for user interaction

------------------------------------------------------------------------

## Features

-   Summarizes YouTube videos into:
    -   Video Title
    -   Key Points
    -   Important Timestamps
    -   Core Takeaway
-   Question & Answer support based on transcript
-   Hindi and English language support
-   Hallucination prevention
-   Handles missing transcripts, invalid links, and errors
-   Telegram-based user interface

------------------------------------------------------------------------

## Setup Instructions

### 1. Clone the repository

``` bash
git clone <your-repo-url>
cd YoutubeSummarizer
```

### 2. Create virtual environment

``` bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Create .env file

Create a file named `.env` in the root folder:

    BOT_TOKEN=your_telegram_bot_token
    OPENROUTER_API_KEY=your_openrouter_api_key

### 5. Run the bot

``` bash
python bot.py
```

------------------------------------------------------------------------

## Architecture Explanation

The bot follows this flow:

1. User sends YouTube link or question via Telegram
2. Telegram forwards message to bot.py
3. bot.py fetches transcript using transcript.py
4. bot.py sends transcript to OpenRouter via openrouter_client.py
5. OpenRouter generates summary or answer
6. bot.py sends result back to user via Telegram

Flow Diagram:
           User
            │
            ▼
       Telegram App
            │
            ▼
          bot.py
         /      \
        ▼        ▼
transcript.py openrouter_client.py
     │              │
     ▼              ▼
YouTube API     OpenRouter API
     │              │
     └──────┬───────┘
            ▼
         bot.py
            │
            ▼
        Telegram
            │
            ▼
           User


### Components

**bot.py** - Main Telegram bot controller - Handles user input - Manages
sessions and language selection

**transcript.py** - Extracts YouTube video ID - Fetches transcript

**openrouter_client.py** - Generates summaries - Answers questions -
Prevents hallucination

------------------------------------------------------------------------

## Design Trade-offs

### 1. Transcript-based answers only

Pros: - Prevents hallucination - Accurate answers

Cons: - Cannot answer questions not present in transcript

### 2. Limiting transcript length

Pros: - Prevents API timeout - Faster response

Cons: - Very long videos may lose some details

### 3. Using OpenRouter instead of local model

Pros: - Better accuracy - Faster implementation

Cons: - Requires internet connection - API dependency

------------------------------------------------------------------------

## Example Screenshots

![Language Selection](screenshots/language_selection.png)

![English Summary](screenshots/english_summary.png)

![Hindi Summary](screenshots/hindi_summary.png)

![Q&A Example](screenshots/qa_example.png)

------------------------------------------------------------------------

## Edge Cases Handled

-   Invalid YouTube link
-   Missing transcript
-   Private or unavailable video
-   Non-English transcript (translated to Hindi/English)
-   Very long videos (transcript safely truncated)
-   API failures (OpenRouter or network errors)
-   Rate limiting (fallback responses shown)
-   Unsupported questions (hallucination prevention)
-   Multiple users simultaneously (session-based storage)
-   Telegram timeout handling

------------------------------------------------------------------------

## Technologies Used

-   Python
-   Telegram Bot API
-   YouTube Transcript API
-   OpenRouter API
-   dotenv

------------------------------------------------------------------------

## Future Improvements

-   Add more languages
-   Add video thumbnail preview
-   Deploy on cloud (AWS / Render)
-   Web dashboard

------------------------------------------------------------------------

## Author

Aryan Aggarwal
aryanaggarwal1515@gmail.com
