```mermaid

erDiagram
    JOURNALS {
        UUID id PK
        VARCHAR name
        VARCHAR user_type_id FK
    }

    USER_TYPES{
        VARCHAR id PK "e.g agent or human"
        VARCHAR name
    }

    FOLDERS {
        UUID id PK
        UUID journal_id FK
        VARCHAR name
        BOOLEAN is_default
    }

    JOURNAL_ENTRIES {
        UUID id PK
        UUID journal_id FK
        UUID folder_id FK
        VARCHAR title
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }

    CONTRIBUTION_TYPES {
        VARCHAR id PK "e.g. voice"
        VARCHAR name
    }

    CONTRIBUTIONS {
        UUID id PK
        UUID journal_entry_id FK
        VARCHAR contribution_type_id FK
        TIMESTAMP created_at
    }

    VOICE_CONTRIBUTIONS {
        UUID contribution_id PK, FK
        UUID recording_id FK
        UUID transcription_id FK "NULL until available"
    }

    RECORDINGS {
        UUID id PK
        FLOAT duration_seconds
        INTEGER sample_rate
        INTEGER channel_count
        VARCHAR audio_format
        TIMESTAMP created_at
    }

    TRANSCRIPTIONS {
        UUID id PK
        VARCHAR status
        VARCHAR transcription_language
        TEXT transcribed_text
        TEXT user_corrected_text
        VARCHAR model_name
        VARCHAR model_version
        TIMESTAMP created_at
        TIMESTAMP updated_at
        TIMESTAMP reviewed_at
        TEXT failure_reason
    }

    JOURNALS ||--o{ FOLDERS : contains
    JOURNALS ||--o{ JOURNAL_ENTRIES : contains
    USER_TYPES ||--o{ JOURNALS : classifies
    FOLDERS ||--o{ JOURNAL_ENTRIES : organizes

    JOURNAL_ENTRIES ||--o{ CONTRIBUTIONS : contains
    CONTRIBUTION_TYPES ||--o{ CONTRIBUTIONS : classifies

    CONTRIBUTIONS ||--o| VOICE_CONTRIBUTIONS : specializes
    VOICE_CONTRIBUTIONS ||--|| RECORDINGS : references
    VOICE_CONTRIBUTIONS o|--|| TRANSCRIPTIONS : references
