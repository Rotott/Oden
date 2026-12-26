import type { Item } from '../types/fileExplorer';
import FileExplorerItem from './FileExplorerItem';

type Props = {
  items: Item[];
  variant: 'sidebar' | 'content';
};

function FileExplorerList({ items, variant }: Props) {
  return (
    <div className={`file-list file-list-${variant}`}>
      {items.map((item) => (
        <FileExplorerItem key={item.id} item={item} variant={variant} />
      ))}
    </div>
  );
}

export default FileExplorerList;
