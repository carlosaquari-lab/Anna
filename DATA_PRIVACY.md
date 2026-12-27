# ANNA data privacy and structure

This document summarizes how ANNA separates projects, participants, and research sessions.

## Project

The project JSON file describes the working materials: videos, timed pauses, hotspots, supports, styles, timing information, audio, and images associated with the project. It must not store participants, the active participant selection, sessions, historical metrics, or clinical data.

Resources created or imported in ANNA are stored as paths relative to the project environment whenever possible. If a video comes from an external location, it must be treated as a local resource belonging to the professional and must not be included in research exports.

## Participants

Participants are stored locally in `anna_data/users.csv`. The stable internal identifier is `id`; the visible name is stored in `name`; `active` allows a participant to be archived or reactivated. The legacy `notes` and `group` fields are retained only for compatibility with older CSV files; they are not displayed in the interface or populated automatically.

## Language preferences

| How ANNA runs on Windows | Preferences file |
|---|---|
| Standalone `ANNA.exe` | `%LOCALAPPDATA%\ANNA\preferences.json` |
| From a source checkout | `anna_data/preferences.json` under the repository root |
| Installed from the Python wheel | `%LOCALAPPDATA%\ANNA\anna_data\preferences.json` |

If the standalone executable's preferences file is missing or invalid, ANNA can recover a valid copy from the old data location beside `ANNA.exe`. A valid file at the new location takes precedence. Recovery preserves the old file.

For compatibility, when `anna_data` does not yet exist, ANNA may copy a valid `preferences.json` and a `users.csv` with a valid header from `emma_data` or `lola_data`. Legacy folders are never deleted or moved automatically. If the canonical folder already exists, `anna_data` is authoritative: files are neither merged nor overwritten, and any conflict is recorded as a technical warning. In the packaged application, a pre-existing `%LOCALAPPDATA%\Emma` root is copied once to `%LOCALAPPDATA%\ANNA` if the latter does not yet exist; the legacy root is preserved unchanged.

ANNA does not request a diagnosis, address, telephone number, email address, date of birth, identity document, medical history, or free-form clinical notes.

## Sessions

Each research session is stored in:

```text
results/
  sessions/
    <session_id>/
      session.json
      events.jsonl
      summary.json
```

`session_id` is generated automatically and does not include participant names. The session stores the participant for that session or its anonymous status, events, timing information, videos, pauses, hotspots, supports, professional annotations, a descriptive summary, and the schema version.

Sessions must not contain absolute paths from the computer, unsolicited clinical information, data from other participants, the application's global selection, or complete copies of the project.

## Exports

The complete local export may include `participant_id` and `participant_name`. The anonymized export retains `participant_id` and excludes visible names (`participant_name`, `user_name`). The legacy `notes` and `group` fields are excluded from exports.

Before CSV files are written, values that appear to be personal absolute paths are replaced with an empty value. UTF-8 encoding is used.

## Technical logs

`results/editor_hotspots_log.jsonl` is a technical log for debugging and internal use. It is not part of the research results and must not be presented as session data. Technical logs must not include participants or complete paths except in a strictly local debugging context.

## Known limitations

Older projects, including those created with Lola, may contain external video paths if they were created before these rules were applied. In that case, ANNA must be able to open them for compatibility, but research exports must avoid disclosing those paths.
