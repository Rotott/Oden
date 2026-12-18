import LiveTranscription from './LiveTranscription';
import RecordingControls from './RecordingControls';
import RecordingMetadata from './RecordingMetadata';

function VoiceRecorder() {
  return (
    <div className="voice-recorder">
      <RecordingControls />
      <RecordingMetadata />
      <LiveTranscription />
       {/*      <LiveTranscription />
       */}
    </div>
  );
}

export default VoiceRecorder;
