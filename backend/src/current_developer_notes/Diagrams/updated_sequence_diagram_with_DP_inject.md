```mermaid

sequenceDiagram
    autonumber

    actor User
    participant Config as OdenConfig
    participant Container as ApplicationContainer

    participant UI as Frontend
    participant UC as CreateVoiceJournalEntry

    participant Conv as AudioConverter

    participant STT as STTProvider / WhisperAdapter
    participant Repo as JournalRepository / SQLiteJournalRepository
    participant Audio as RecordingStorage / LocalAudioStorage

    participant DB as SQLite Database
    participant FS as Local Filesystem

    rect rgba(0, 0, 0, 0.28)
        Note over Config,Container: APPLICATION STARTUP / DEPENDENCY INJECTION

        Config->>Container: Load configuration

        Container->>Container: Select implementations
        Note over Container: metadata = SQLite<br/>audio = Local filesystem<br/>STT = Whisper

        Container->>UC: Construct with injected dependencies

        Note over UC,Audio: Application service depends on ports.<br/>Concrete adapters are injected at startup.
    end

    rect rgb(0, 0, 0, 0.28)
        Note over User,FS: AUDIO RECORDING AND PERSISTENCE

        User->>UI: Record audio
        UI->>UC: Submit audio + entry information

        UC->>Conv: Convert PCM to FLAC
        Conv-->>UC: FLAC bytes

        UC->>UC: Create JournalEntry
        UC->>UC: Create VoiceContribution and Recording

        UC->>Audio: save(recording, audio_data)
        Audio->>FS: Write FLAC file
        FS-->>Audio: Success
        Audio-->>UC: Success

        UC->>STT: transcribe(STTInput)
        STT-->>UC: STTResult

        UC->>UC: Create Transcription
        UC->>UC: Attach Transcription to VoiceContribution

        UC->>Repo: create(journal_entry)
        Repo->>DB: Persist journal metadata
        DB-->>Repo: Success
        Repo-->>UC: Success

        UC-->>UI: Created JournalEntry
        UI-->>User: Display entry and transcription
    end

    Note over STT,Audio: Alternative implementations can be selected<br/>without changing CreateVoiceJournalEntry.
