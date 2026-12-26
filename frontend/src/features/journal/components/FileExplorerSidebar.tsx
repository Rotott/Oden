import type { Item, Entry, Folder } from '../types/fileExplorer';
import FileExplorerList from './FileExplorerList';
import './FileExplorerSidebar.css';

type Props = {
  items: Item[];
  selectedEntryId: string | null;
  expandedFolderIds: Set<string>;
  onEntrySelect: (entry: Entry) => void;
  onFolderToggle: (folder: Folder) => void;
  onFolderNavigate: (folder: Folder) => void;
};

function FileExplorerSidebar({
  items,
  selectedEntryId,
  expandedFolderIds,
  onEntrySelect,
  onFolderToggle,
  onFolderNavigate,
}: Props) {
  return (
    <aside className="file-sidebar">
      <div className="sidebar-header">
        <h3>Explorer</h3>
      </div>

      <FileExplorerList
        items={items}
        variant="sidebar"
        selectedEntryId={selectedEntryId}
        expandedFolderIds={expandedFolderIds}
        onEntrySelect={onEntrySelect}
        onFolderToggle={onFolderToggle}
        onFolderNavigate={onFolderNavigate}
      />
    </aside>
  );
}

export default FileExplorerSidebar;
