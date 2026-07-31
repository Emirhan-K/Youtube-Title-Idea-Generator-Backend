# YouTube Title Idea Generator — Backend

A small Flask service with a single job: take a video description plus the caller's own
OpenAI API key, run it through a YouTube-SEO system prompt, and return ten title ideas.

Companion frontend:
[Youtube-Title-Idea-Generator](https://github.com/Emirhan-K/Youtube-Title-Idea-Generator).

## Design note: the key belongs to the caller

The service holds no API key of its own. Each request carries the user's key, it is used
for that one OpenAI call and then dropped — nothing is written to disk, no database, no
session. That keeps the deployment free to run and means a leak here exposes no
credentials.

The flip side, and it is worth being explicit about: the key travels in a JSON body, so
this must only ever be served over HTTPS.

## API

### `POST /generate-titles`

```json
{
  "api_key": "sk-...",
  "topic": "A beginner's guide to soldering",
  "category": "Education",
  "tone": "Casual",
  "language": "English",
  "model": "gpt-4o"
}
```

`model` is optional and defaults to `gpt-3.5-turbo`. Every other field is required; a
missing one returns `400` with a message naming what is needed.

**Response**

```json
{ "titles": ["...ten titles separated by newlines..."] }
```

The titles come back as OpenAI returned them — one string containing ten newline-separated
lines, which the frontend splits.

**Known wart:** anything that fails inside the OpenAI call — an invalid key, a rate limit,
a network error — is swallowed in `openai_service.py` and comes back as `200` with
`{"titles": []}` instead of an error status. Only failures outside that call reach the
`500` handler in `routes.py`. Worth fixing before anyone else builds against this.

```bash
curl -X POST http://localhost:5001/generate-titles \
  -H 'Content-Type: application/json' \
  -d '{"api_key":"sk-...","topic":"soldering for beginners","category":"Education","tone":"Casual","language":"English"}'
```

## The prompt

The whole point of the service is in `config.py`: a system prompt that tells the model to
write as a YouTube SEO strategist — searchable keywords, the important part inside the
first 60 characters, under 70 characters overall, idiomatic in the requested language,
curiosity without dishonest clickbait, and ten bare lines with no numbering or quotes.

Editing that string is how you change the output. It is deliberately the only place the
behaviour lives.

## Running it

```bash
pip install -r requirements.txt
python app.py                       # http://localhost:5001
```

No environment variables are needed — `python-dotenv` is loaded for convenience but
nothing is currently read from `.env`, since the API key arrives per request. `PORT`
overrides the listening port.

Production:

```bash
gunicorn app:app
```

which is what the `Procfile` runs on Railway.

## Project layout

```
app.py              # Flask app factory, CORS, blueprint registration
routes.py           # POST /generate-titles — validation and error mapping
openai_service.py   # the OpenAI Chat Completions call
config.py           # API URL and the system prompt
```

CORS is open to all origins, which suits a browser frontend on a different host. If you
deploy this for yourself, narrow it to your own domain.

## License

MIT — see [LICENSE](LICENSE).
