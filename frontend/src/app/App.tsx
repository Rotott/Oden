import NavigationSidebar from '../components/layout/NavigationSidebar';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import HomePage from '../pages/HomePage';
import RecordingPage from '../pages/RecordingPage';
import SettingsPage from '../pages/SettingsPage';
import { navigationLinks } from '../config/navigation/navigation';
import './App.css';
import JournalPage from '../pages/JournalPage';

function App() {
  return (
    <BrowserRouter>
      <div className="app-layout">
        <NavigationSidebar links={navigationLinks} />

        <main className="main-content">
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/journalpage" element={<JournalPage />} />
            <Route path="/recording" element={<RecordingPage />} />
            <Route path="/settings" element={<SettingsPage />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

export default App;
