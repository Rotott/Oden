import type { Item } from '../types/fileExplorer';
import FileExplorerList from './FileExplorerList';

type Props = {
  items: Item[];
};

function FileExplorerContent({ items }: Props) {
  return (
    <div className="file-content">
      <FileExplorerList items={items} variant="content" />
    </div>
  );
}

export default FileExplorerContent;
