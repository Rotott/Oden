import type { Item, Entry, Folder } from '../types/fileExplorer';
import FileExplorerItem from './FileExplorerItem';

type Props = {
  items: Item[];
  variant: 'sidebar' | 'content';
  selectedEntryId: string | null;
  expandedFolderIds: Set<string>;
  onEntrySelect: (entry: Entry) => void;
  onFolderToggle: (folder: Folder) => void;
  onFolderNavigate: (folder: Folder) => void;
};

function FileExplorerList({
  items,
  variant,
  selectedEntryId,
  expandedFolderIds,
  onEntrySelect,
  onFolderToggle,
  onFolderNavigate,
}: Props) {
  const sortedItems = [...items].sort((a, b) => {
    const aIsFolderAndBIsNot = a.type === 'folder' && b.type !== 'folder';
    const bIsFolderAndAIsNot = a.type !== 'folder' && b.type === 'folder';

    if (aIsFolderAndBIsNot) {
      return -1;
    }
    if (bIsFolderAndAIsNot) {
      return 1;
    }

    return 0;
  });

  return (
    <div className={`file-list file-list-${variant}`}>
      {sortedItems.map((item) => (
        <FileExplorerItem
          key={item.id}
          item={item}
          variant={variant}
          selectedEntryId={selectedEntryId}
          expandedFolderIds={expandedFolderIds}
          onEntrySelect={onEntrySelect}
          onFolderToggle={onFolderToggle}
          onFolderNavigate={onFolderNavigate}
        />
      ))}
    </div>
  );
}

export default FileExplorerList;
