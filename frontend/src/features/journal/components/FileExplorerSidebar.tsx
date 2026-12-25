import type { Item } from '../types/fileExplorer';
import FileExplorerItem from './FileExplorerItem';
import './FileExplorerSidebar.css';

type Props = {
  items: Item[];
};

function FileExplorerSidebar({ items }: Props) {
  return (
    <aside className="file-sidebar">
      <div className="sidebar-header">
        <h3>Explorer</h3>
      </div>
      <div className="file-list">
      {items.map((item) => (
        <FileExplorerItem key={item.id} item={item} />
      ))}
      </div>
    </aside>
  );
}

export default FileExplorerSidebar;
