import type { Item } from '../types/fileExplorer';
import FileExplorerList from './FileExplorerList';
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

      <FileExplorerList items={items} variant="sidebar" />
    </aside>
  );
}

export default FileExplorerSidebar;
