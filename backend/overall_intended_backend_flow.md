```mermaid
sequenceDiagram
    autonumber
    actor Client as Client
    participant API as Audio API / Handler
    participant EntryService as JournalEntryService
    participant VoiceService as VoiceContributionService

    box Domain
        participant Entry as JournalEntry
        participant Contribution as VoiceContribution
        participant Recording as Recording
        participant Transcription as Transcription
    end

    box Application Ports
        participant STTPort as STTProvider
        participant StoragePort as RecordingStorage
    end

    box Infrastructure
        participant STT as STT Adapter
        participant Encoder as PCM-to-FLAC Converter
        participant Storage as LocalAudioStorage
        participant FS as Filesystem
    end

    Client->>API: Send audio (PCM samples + metadata)
    API->>EntryService: add_voice_contribution(entry_id, audio, metadata)

    EntryService->>Entry: Retrieve JournalEntry
    Entry-->>EntryService: JournalEntry

    EntryService->>VoiceService: create_voice_contribution(audio, metadata)

    VoiceService->>Recording: Create Recording
    Recording-->>VoiceService: Recording

    VoiceService->>Contribution: Create VoiceContribution(recording, transcription=None)
    Contribution-->>VoiceService: VoiceContribution

    par Transcription processing
        VoiceService->>STTPort: transcribe(pcm_audio, metadata)
        STTPort->>STT: transcribe(input)

        alt Transcription successful
            STT-->>STTPort: STTResult
            STTPort-->>VoiceService: STTResult
            VoiceService->>Transcription: Create Transcription from STTResult
            Transcription-->>VoiceService: Transcription
            VoiceService->>Contribution: Set transcription
        else Transcription failed
            STT-->>STTPort: STT error
            STTPort-->>VoiceService: STT exception
            Note over Contribution: transcription remains None
        end

    and Audio persistence
        VoiceService->>Encoder: convert_pcm_to_flac(pcm, sample_rate)
        Encoder->>Encoder: Validate parameters
        Encoder->>Encoder: Encode PCM as FLAC
        Encoder-->>VoiceService: FLAC bytes
        VoiceService->>StoragePort: save(recording, flac_bytes)
        StoragePort->>Storage: save(recording, flac_bytes)
        Storage->>Storage: Validate audio format and data
        Storage->>Storage: Derive storage path
        Storage->>FS: Create directories
        Storage->>FS: Open file (exclusive creation)
        Storage->>FS: Write FLAC bytes
        FS-->>Storage: Write completed
        Storage-->>StoragePort: None
        StoragePort-->>VoiceService: None
    end

    VoiceService-->>EntryService: VoiceContribution
    EntryService->>Entry: add_contribution(voice_contribution)
    Entry-->>EntryService: Updated JournalEntry

    EntryService-->>API: Updated JournalEntry
    API-->>Client: Success response