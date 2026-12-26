import LiveTranscription from './LiveTranscription';
import RecordingControls from './RecordingControls';
import RecordingMetadata from './RecordingMetadata';

interface VoiceRecorderProps {
  isRecording?: boolean;
  onToggleRecording?: () => void;
  transcript?: string;
}

function VoiceRecorder({
  isRecording = false,
  onToggleRecording,
  transcript = '',
}: VoiceRecorderProps) {
  return (
    <div className={`voice-recorder ${isRecording ? 'is-recording' : ''}`}>
      <RecordingControls isRecording={isRecording} onToggleRecording={onToggleRecording} />
      <RecordingMetadata />
      <LiveTranscription transcript={transcript} />
    </div>
  );
}

export default VoiceRecorder;
