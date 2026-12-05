# Data and storage

[← Back to ODEN Architecture](../architecture/architecture.md)

## Purpose

This document defines the organization and default locations of ODEN's project resources, runtime data, models, and local configuration.

The architectural requirements governing personal data storage, external transfers, ownership, portability, and deletion should be defined in the [Data storage constraints - documentation](../../architecture/constraints/data-storage.md).

## Storage categories
| Category | Storage | Repository |
|---|---|---|
| Source code | Project repository | Included |
| Public resources | [`data/public`](../../data/public)| Included |
| Audio recordings | [`data/private`](../../data/private) | Excluded |
| Transcripts | [`data/private`](../../data/private) | Excluded |
| Datasets | [`data/private`](../../data/private) | Excluded |
| Models/checkpoints | [`data/private`](../../data/private) | Excluded |
| Private configuration | [`data/private`](../../data/private) | Excluded |

## Data directory

ODEN stores project data under the repository's [`data/`](../../data/)
directory.

The directory separates public project resources from private runtime
data.

``` text
Oden/
├── data/
│   ├── public/
│   └── private/
├── src/
└── ...
```

### Public data

`data/public/` contains non-sensitive project resources that may be committed to version control.

Examples include: - Public reference datasets - Curated example data - Other non-sensitive project resources

### Private data

`data/private/` contains personal, sensitive, or locally generated runtime data.

This directory is excluded from version control.

Examples include: - Original audio recordings - Transcripts and corrected transcripts - Personal datasets - Downloaded models and
checkpoints - Runtime-generated data - Other personal application data 

## Private data structure

The initial private data structure is:

``` text
data/
├── public/
└── private/
    ├── audio/
    │   └── recordings/
    │       └── YYYY/
    │           └── MM/
    │               └── DD/
    │                   └── {recording_id}.flac
    ├── transcripts/
    ├── datasets/
    ├── models/
    └── cache/
```


  
 | Directory | Purpose | 
 |---|---|
  | `audio/`        |   Audio recordings and related files|
  | `transcripts/`  |   Transcripts and corrections|
  | `datasets/`     |   Private datasets used fordevelopment, training, or evaluation|
  | `models/`       |   Downloaded models and training checkpoints|
  | `cache/`        |   Temporary or reproducible data|

Subdirectories shall be introduced as required by implemented functionality. This structure does not prescribe database schemas or storage backends and are subject to change.

## Audio recordings

Audio recordings are stored locally in FLAC format.

The initial naming and organization convention is:

-   Format: FLAC (`.flac`)
-   Directory hierarchy: `YYYY/MM/DD`
-   Date basis: Recording start date in UTC
-   Filename: `{recording_id}.flac`
-   Identifier: UUID version 4
-   Collision handling: Existing recordings must never be overwritten.

The recording identifier is independent of journal-entry identifiers. 

The filesystem location is derived by the storage implementation from the recording's  dentifier and recording start timestamp. The domain model does not contain filesystem paths or storage-specific information.

## Configuration

Machine-specific settings, private configuration, credentials, and local paths shall remain outside the repository. Public configuration templates and non-sensitive examples may be included in the repository.

## Repository exclusions

Private data shall not be committed to version control.

The repository's `.gitignore` excludes:

-   `data/private/`
-   Local configuration and credentials
-   Temporary and cache files
-   Other machine-specific or sensitive runtime data


## Future storage changes

The current directory structure is an initial organizational convention, not a commitment to a particular storage implementation.

Storage implementations should remain replaceable, and application components should not depend directly on filesystem paths.

[← Back to ODEN Architecture](../architecture/architecture.md)