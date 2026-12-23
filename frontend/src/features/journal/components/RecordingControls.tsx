import { Mic, Square } from 'lucide-react';

interface RecordingControlsProps {
  isRecording?: boolean;
  onToggleRecording?: () => void;
}

function RecordingControls({ isRecording = false, onToggleRecording }: RecordingControlsProps) {
  return (
    <div className="recording-controls">
      <div className="recording-status">
        <span className="status-dot" />
        {isRecording ? 'Recording in progress' : 'Ready to record'}
      </div>
      <p className="recording-timer">0:00</p>
      <button
        type="button"
        className="record-button"
        onClick={onToggleRecording}
        aria-pressed={isRecording}
        aria-label={isRecording ? 'Stop recording' : 'Start recording'}
      >
        {isRecording ? <Square size={22} /> : <Mic size={26} />}
      </button>
    </div>
  );
}

export default RecordingControls;
