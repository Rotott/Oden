import { useState } from 'react';
import type { Item } from '../types/fileExplorer';

type Prop = {
  item: Item;
};

function FileExplorerItem({ item }: Prop) {
  const [expanded, setExpanded] = useState(false);

  if (item.type == 'entry') {
    return <div className="file-item" title={item.name}> <span className='file-item-name'>{item.name}</span></div>;
  }

  return (
    <div>
      <div
        className="file-item"
        onClick={() => {
          setExpanded(!expanded);
        }}
      >
        {item.name}
      </div>

      {expanded && (
        <div style={{ paddingLeft: 16 }}>
          {item.children.map((child) => (
            <FileExplorerItem key={child.id} item={child} />
          ))}
        </div>
      )}
    </div>
  );
}

export default FileExplorerItem;
