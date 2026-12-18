import { useNavigate } from 'react-router-dom';
import { ROUTES } from '../config/routes';

function JournalPage() {
  const navigate = useNavigate();

  return (
    <main>
      <h1>Hello from JournalPage</h1>
      <button onClick={() => navigate(ROUTES.RECORDING)}>Add new </button>
    </main>
  );
}

export default JournalPage;
