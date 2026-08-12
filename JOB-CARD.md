# AI Triage Job Card

## What it does

The AI endpoint classifies an incoming support message so it can be routed to the appropriate team.

## Input

A text message from a user describing an issue or request.

Example:

"Task creation is failing with a server error."

## Output

The AI must return:

- category
- urgency
- confidence
- reason

## Allowed categories

- billing
- bug
- feature
- other

## Allowed urgency levels

- low
- normal
- high

## Rules

The AI must never:

- invent a category outside the allowed list
- invent an urgency level outside the allowed list
- return fields outside the defined output schema
- return unsupported claims

## When unsure

The AI should return:

- category: other
- low confidence
- a short explanation of why the message is unclear