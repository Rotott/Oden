import { useState } from 'react';
import type { Item } from '../types/fileExplorer';
import FileExplorerList from './FileExplorerList';

type Props = {
  item: Item;
  variant: 'sidebar' | 'content';
};

function FileExplorerItem({ item, variant }: Props) {
  const [expanded, setExpanded] = useState(false);

  const isFolder = item.type === 'folder';

  return (
    <div className={`file-item-container file-item-${variant}`}>
      <div
        className="file-item"
        title={item.name}
        onClick={() => {
          if (isFolder) {
            setExpanded((prev) => !prev);
          }
        }}
      >
        <span className="file-item-name">{item.name}</span>
      </div>

      {isFolder && expanded && (
        <div className="file-item-children">
          <FileExplorerList items={item.children} variant={variant} />
        </div>
      )}
    </div>
  );
}

export default FileExplorerItem;
