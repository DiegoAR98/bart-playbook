# The run that quit after 3 of its 45 minutes

## What happened

A scheduled headless run (`claude -p`) had a list of repos to read and fold into my notes. The prompt told it: "you have about 45 minutes".

## How it showed up

It stopped after about 3 minutes. It had finished only part of the list, although there was plenty of time left.

## Root cause

A model has no clock. "About 45 minutes" gave it nothing to measure against, so it guessed how much time had passed and wrapped up early.

## Fix

The wrapper script now puts real start and stop times in the prompt. The model is told to check the time before each item and not to stop on its own judgement. It may also group a very busy repo by theme instead of going commit by commit.

```bash
START=$(date +%H:%M)
STOP=$(date -d '+45 minutes' +%H:%M)
claude -p "Start: $START. Stop: $STOP.
Run 'date' before each item. Keep going until the list is done
or the stop time has passed."
```

The hard limit stays outside the model, as a `timeout` on the command.

## Takeaway

Don't give a model a duration. Give it a deadline and a way to read the time. Enforce the real limit in the script.
