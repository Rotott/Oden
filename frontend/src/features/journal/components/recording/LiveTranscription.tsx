interface LiveTranscriptionProps {
  transcript?: string;
}

function LiveTranscription({ transcript = '' }: LiveTranscriptionProps) {
  const trimmed = transcript.trim();
  const wordCount = trimmed ? trimmed.split(/\s+/).length : 0;

  return (
    <div className="live-transcription">
      <div className="section-heading">
        <div>
          <h3>Transcription</h3>
        </div>
        <span className="word-count">
          {wordCount} {wordCount === 1 ? 'word' : 'words'}
        </span>
      </div>

      <div className="transcription-field">
        <p>Your transcription will appear here...</p>
      </div>
    </div>
  );
}

export default LiveTranscription;
