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
    name: 'TODO',
    children: [
      { id: '2', type: 'entry', name: 'Things to do this week' },
      { id: '3', type: 'entry', name: 'Upcoming appointments' },
      { id: '4', type: 'entry', name: 'Weekend plans' },
      { id: '5', type: 'entry', name: 'Long-term goals' },
    ],
  },
  {
    id: '6',
    type: 'folder',
    name: 'Home',
    children: [
      { id: '7', type: 'entry', name: 'Kitchen renovation ideas' },
      { id: '8', type: 'entry', name: 'Monthly expenses' },
      { id: '9', type: 'entry', name: 'Cleaning schedule' },
      { id: '10', type: 'entry', name: 'Things to fix around the house' },
      {
        id: '11',
        type: 'folder',
        name: 'Recipes',
        children: [
          { id: '12', type: 'entry', name: 'Weekly meal prep' },
          { id: '13', type: 'entry', name: 'Favorite pasta recipes' },
          { id: '14', type: 'entry', name: 'Breakfast ideas' },
        ],
      },
    ],
  },
  {
    id: '15',
    type: 'folder',
    name: 'Work',
    children: [
      { id: '16', type: 'entry', name: 'Project roadmap Q1' },
      { id: '17', type: 'entry', name: 'Meeting notes - Monday' },
      { id: '18', type: 'entry', name: 'Ideas for the new dashboard' },
      { id: '19', type: 'entry', name: 'Weekly progress report' },
      { id: '20', type: 'entry', name: 'Feedback from design team' },
      {
        id: '21',
        type: 'folder',
        name: 'Projects',
        children: [
          { id: '22', type: 'entry', name: 'Website redesign' },
          { id: '23', type: 'entry', name: 'Mobile app improvements' },
          { id: '24', type: 'entry', name: 'API documentation' },
        ],
      },
    ],
  },
  {
    id: '25',
    type: 'folder',
    name: 'Shopping',
    children: [
      { id: '26', type: 'entry', name: 'Grocery list' },
      { id: '27', type: 'entry', name: 'Things for the apartment' },
      { id: '28', type: 'entry', name: 'Birthday gifts' },
      { id: '29', type: 'entry', name: 'Tech wishlist' },
      { id: '30', type: 'entry', name: 'Clothes for winter' },
    ],
  },
  {
    id: '31',
    type: 'folder',
    name: 'Personal',
    children: [
      { id: '32', type: 'entry', name: '2026 goals and reflections' },
      { id: '33', type: 'entry', name: 'Books to read' },
      { id: '34', type: 'entry', name: 'Travel bucket list' },
      { id: '35', type: 'entry', name: 'Things I am grateful for' },
    ],
  },
  {
    id: '36',
    type: 'folder',
    name: 'Ideas',
    children: [
      { id: '37', type: 'entry', name: 'Side project ideas' },
      { id: '38', type: 'entry', name: 'App feature inspiration' },
      { id: '39', type: 'entry', name: 'Business ideas' },
      { id: '40', type: 'entry', name: 'Random thoughts' },
    ],
  },
  {
    id: '41',
    type: 'entry',
    name: 'Welcome to my journal',
  },
  {
    id: '42',
    type: 'entry',
    name: 'My plans for next year',
  },
  {
    id: '43',
    type: 'entry',
    name: 'A few thoughts about today',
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
          <FileExplorerContent items={tempItems} />
        </div>
      </div>

      <FileExplorerSidebar items={tempItems} />
    </div>
  );
}

export default JournalPage;
