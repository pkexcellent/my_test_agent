# Wiki Check Prompt

Use this prompt in Copilot Chat (Agent mode) to check Confluence wiki content through the local project scripts.

## Input

- Query text to search in Confluence wiki.

## Steps

1. Run `python3 scripts/fetch-wiki.py "<query>"` from the project root.
2. Parse JSON response and list top matching pages.
3. Return for each result:
   - title
   - content type
   - web URL
4. If no results are found, suggest one alternate query.

## Example ask

Find wiki pages about FITS authentication flow.
