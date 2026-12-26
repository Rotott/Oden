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
  return (
    <div className={`file-list file-list-${variant}`}>
      {items.map((item) => (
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
