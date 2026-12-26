import type { Item,Entry, Folder} from '../types/fileExplorer';
import FileExplorerList from './FileExplorerList';

type Props = {
  items: Item[];
  selectedEntryId: string | null;
  onEntrySelect: (entry: Entry) => void;
  onFolderNavigate: (folder: Folder) => void;
};

function FileExplorerContent({
  items,
  selectedEntryId,
  onEntrySelect,
  onFolderNavigate,
}: Props) {
  return (
    <div className="file-content">
      <FileExplorerList
        items={items}
        variant="content"
        selectedEntryId={selectedEntryId}
        expandedFolderIds={new Set()}
        onEntrySelect={onEntrySelect}
        onFolderToggle={() => {}}
        onFolderNavigate={onFolderNavigate}
      />
    </div>
  );
}

export default FileExplorerContent;
