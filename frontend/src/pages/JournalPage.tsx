import { useMemo, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { ROUTES } from '../config/routes';
import FileExplorerSidebar from '../features/journal/components/FileExplorerSidebar';
import FileExplorerContent from '../features/journal/components/FileExplorerContent';
import EntryPanel from '../features/journal/components/EntryPanel';
import type { Entry, Folder, Item } from '../features/journal/types/fileExplorer';
import {
  findEntryById,
  findFolderById,
  findFolderPath,
} from '../features/journal/utils/fileExplorerUtils';
import './JournalPage.css';
const tempItems: Item[] = [
  {
    id: '1',
    type: 'folder',
    name: 'TODO',
    children: [
      {
        id: '2',
        type: 'entry',
        name: 'Things to do this week LOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOONNNG',
      },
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

  const [currentFolderId, setCurrentFolderId] = useState<string | null>(null);
  const [selectedEntryId, setSelectedEntryId] = useState<string | null>(null);
  const [expandedFolderIds, setExpandedFolderIds] = useState<Set<string>>(new Set());
  const [isEntryPanelExpanded, setIsEntryPanelExpanded] = useState(false);

  const currentFolder = currentFolderId ? findFolderById(tempItems, currentFolderId) : null;

  // If the current folder cannot be found, fall back to the root.
  const visibleItems = currentFolder?.children ?? tempItems;

  const breadcrumbs = currentFolderId ? (findFolderPath(tempItems, currentFolderId) ?? []) : [];

  const selectedEntry = useMemo(
    () => (selectedEntryId ? findEntryById(tempItems, selectedEntryId) : null),
    [selectedEntryId]
  );

  const handleEntrySelect = (entry: Entry) => {
    setSelectedEntryId(entry.id);
    setIsEntryPanelExpanded(false);
  };

  const handleFolderToggle = (folder: Folder) => {
    setExpandedFolderIds((previous) => {
      const next = new Set(previous);

      if (next.has(folder.id)) {
        next.delete(folder.id);
      } else {
        next.add(folder.id);
      }

      return next;
    });
  };

  const handleFolderNavigate = (folder: Folder) => {
    setCurrentFolderId(folder.id);

    // Keep the entire path to the current folder expanded in the sidebar.
    const folderPath = findFolderPath(tempItems, folder.id) ?? [];

    setExpandedFolderIds((previous) => {
      const next = new Set(previous);

      folderPath.forEach((pathFolder) => {
        next.add(pathFolder.id);
      });

      return next;
    });
  };

  const handleBreadcrumbNavigate = (folder: Folder | null) => {
    setCurrentFolderId(folder?.id ?? null);
  };

  const handleCloseEntryPanel = () => {
    setSelectedEntryId(null);
    setIsEntryPanelExpanded(false);
  };

  return (
    <div className="journal-page">
      <main className="journal-main">
        <div className="journal-header-row">
          <h1 className="journal-header">{currentFolder?.name ?? 'All entries'}</h1>

          <button
            type="button"
            className="new-entry-btn"
            onClick={() => navigate(ROUTES.RECORDING)}
          >
            New entry
          </button>
        </div>

        <nav className="journal-breadcrumbs" aria-label="Breadcrumb">
          <button
            type="button"
            onClick={() => handleBreadcrumbNavigate(null)}
            className={!currentFolder ? 'is-current' : ''}
          >
            All entries
          </button>

          {breadcrumbs.map((folder, index) => (
            <span className="breadcrumb-segment" key={folder.id}>
              <span className="breadcrumb-separator" aria-hidden="true">
                /
              </span>

              <button
                type="button"
                onClick={() => handleBreadcrumbNavigate(folder)}
                className={index === breadcrumbs.length - 1 ? 'is-current' : ''}
              >
                {folder.name}
              </button>
            </span>
          ))}
        </nav>

        <div className="journal-content">
          <FileExplorerContent
            items={visibleItems}
            selectedEntryId={selectedEntryId}
            onEntrySelect={handleEntrySelect}
            onFolderNavigate={handleFolderNavigate}
          />
        </div>
      </main>
      {selectedEntry && (
        <EntryPanel
          entry={selectedEntry}
          expanded={isEntryPanelExpanded}
          onClose={handleCloseEntryPanel}
          onToggleExpanded={() => setIsEntryPanelExpanded((previous) => !previous)}
        />
      )}
      <FileExplorerSidebar
        items={tempItems}
        selectedEntryId={selectedEntryId}
        expandedFolderIds={expandedFolderIds}
        onEntrySelect={handleEntrySelect}
        onFolderToggle={handleFolderToggle}
        onFolderNavigate={handleFolderNavigate}
      />
    </div>
  );
}

export default JournalPage;
