import VoiceRecorder from '../features/journal/components/VoiceRecorder';
import './RecordingPage.css';
function RecordingPage() {
  return (
    <div className="recording-page">
      <h1>Recording</h1>
      <main className="main-content">
        <VoiceRecorder />
      </main>
    </div>
  );
}

export default RecordingPage;
