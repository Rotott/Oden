import { useState } from 'react';
import { Sun, Moon } from 'lucide-react';

function SettingsPage() {
  const [isCream, setIsCream] = useState(document.documentElement.dataset.theme === 'cream');

  const toggleTheme = () => {
    if (isCream) {
      delete document.documentElement.dataset.theme;
    } else {
      document.documentElement.dataset.theme = 'cream';
    }

    setIsCream(!isCream);
  };

  return (
    <main>
      <h1>Hello from Settings</h1>
      <div className="navsidebar-footer">
        <button type="button" className="navsidebar-theme-toggle" onClick={toggleTheme}>
          {isCream ? <Moon size={20} /> : <Sun size={20} />}
          <span>{isCream ? 'Lifted Dark Mode' : 'Cream Mode'}</span>
        </button>
      </div>
    </main>
  );
}

export default SettingsPage;
