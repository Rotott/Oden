import type { Entry, Folder, Item } from '../types/fileExplorer';
import FileExplorerList from './FileExplorerList';
import './FileExplorerItem.css';

type Props = {
  item: Item;
  variant: 'sidebar' | 'content';
  selectedEntryId: string | null;
  expandedFolderIds: Set<string>;
  onEntrySelect: (entry: Entry) => void;
  onFolderToggle: (folder: Folder) => void;
  onFolderNavigate: (folder: Folder) => void;
};

function FileExplorerItem({
  item,
  variant,
  selectedEntryId,
  expandedFolderIds,
  onEntrySelect,
  onFolderToggle,
  onFolderNavigate,
}: Props) {
  const isFolder = item.type === 'folder';
  const isExpanded = isFolder && expandedFolderIds.has(item.id);
  const isSelected = !isFolder && selectedEntryId === item.id;

  const handleClick = () => {
    if (isFolder) {
      if (variant === 'sidebar') {
        onFolderToggle(item);
      } else {
        onFolderNavigate(item);
      }
    } else {
      onEntrySelect(item);
    }
  };

  const handleDoubleClick = () => {
    if (isFolder && variant === 'sidebar') {
      onFolderNavigate(item);
    }
  };

  return (
    <div className={`file-item-container file-item-${variant}`}>
      <button
        type="button" /* todo why is type needed */
        className={[
          'file-item',
          isFolder ? 'file-item-folder' : 'file-item-entry',
          isSelected ? 'is-selected' : '',
        ]
          .filter(Boolean)
          .join(' ')}/*todo how dose this work */
        title={item.name}
        onClick={handleClick}
        onDoubleClick={handleDoubleClick}
        aria-expanded={isFolder && variant === 'sidebar' ? isExpanded : undefined}
        aria-current={isSelected ? 'page' : undefined}
      >
        {isFolder && (
          <span className="file-item-chevron" aria-hidden="true">
            {variant === 'sidebar' ? (isExpanded ? '▾' : '▸') : '▸'}
          </span>
        )} 
        /*todo remove/add actual icons? */

        <span className="file-item-name">{item.name}</span>
      </button>

      {isFolder && variant === 'sidebar' && isExpanded && (
        <div className="file-item-children">
          <FileExplorerList
            items={item.children}
            variant="sidebar"
            selectedEntryId={selectedEntryId}
            expandedFolderIds={expandedFolderIds}
            onEntrySelect={onEntrySelect}
            onFolderToggle={onFolderToggle}
            onFolderNavigate={onFolderNavigate}
          />
        </div>
      )}
    </div>
  );
}

export default FileExplorerItem;