import { useState } from 'react';
import VoiceRecorder from '../features/journal/components/recording/VoiceRecorder';
import './RecordingPage.css';

function RecordingPage() {
  const [isRecording, setIsRecording] = useState(false);

  const handleToggleRecording = () => {
    setIsRecording((prev) => !prev);
  };

  return (
    <div className="recording-page">
      <h1>Recording</h1>
      <div className="recording-container">
        <VoiceRecorder isRecording={isRecording} onToggleRecording={handleToggleRecording} />
      </div>
    </div>
  );
}

export default RecordingPage;
