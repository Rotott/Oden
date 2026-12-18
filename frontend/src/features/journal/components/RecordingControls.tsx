import { Mic } from 'lucide-react';

function RecordingControls() {
  return (
    <div className="recording-controls">
      <div className="recording-status">
        <span className="status-dot" />
        Ready to record
      </div>
      <p className="recording-timer">0:00</p>
      <button className="record-button">
        <Mic size={26} />
      </button>
    </div>
  );
}

export default RecordingControls;
