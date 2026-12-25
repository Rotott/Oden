import { useNavigate } from 'react-router-dom';
import { ROUTES } from '../config/routes';
import FileExplorerSidebar from '../features/journal/components/FileExplorerSidebar';
import FileExplorerContent from '../features/journal/components/FileExplorerContent';
import type { Item } from '../features/journal/types/fileExplorer';
import './JournalPage.css';

const tempItems: Item[] = [
  {
    id: '1',
    type: 'folder',
    name: 'src',
    children: [
      {
        id: '2',
        type: 'entry',
        name: 'App',
      },
      {
        id: '3',
        type: 'folder',
        name: 'components',
        children: [
          {
            id: '4',
            type: 'entry',
            name: 'Button',
          },
        ],
      },
    ],
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'packageee1eeeeeeeeeeeeeeeeeeeeeeee1eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee',
  },
  {
    id: '5',
    type: 'entry',
    name: 'packageee1 eeeeeeeeeeeeeeeeeeeeeeee1 eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package',
  },
  {
    id: '5',
    type: 'entry',
    name: 'package1',
  },
];

function JournalPage() {
  const navigate = useNavigate();

  return (
    <div className="journal-page">
      <div className="journal-main">
        <h1 className="journal-header">All entries</h1>
        <button className="new-entry-btn" onClick={() => navigate(ROUTES.RECORDING)}>
          New entry{' '}
        </button>

        <div className="journal-content">
          <FileExplorerContent />
        </div>
      </div>

      <FileExplorerSidebar items={tempItems} />
    </div>
  );
}

export default JournalPage;
