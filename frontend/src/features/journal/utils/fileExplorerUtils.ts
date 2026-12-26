import type { Entry, Folder, Item } from '../types/fileExplorer';

//TODO ADD FUNCTION DOCS 
export function findFolderById(
  items: Item[],
  folderId: string,
): Folder | null {
  for (const item of items) {
    if (item.type !== 'folder') continue;

    if (item.id === folderId) {
      return item;
    }

    const found:Folder|null = findFolderById(item.children, folderId);

    if (found) {
      return found;
    }
  }

  return null;
}

//TODO ADD FUNCTION DOCS 
export function findEntryById(
  items: Item[],
  entryId: string,
): Entry | null {
  for (const item of items) {
    if (item.type === 'entry' && item.id === entryId) {
      return item;
    }

    if (item.type === 'folder') {
      const found:Entry|null = findEntryById(item.children, entryId);

      if (found) {
        return found;
      }
    }
  }

  return null;
}

//TODO ADD FUNCTION DOCS 
export function findFolderPath(
  items: Item[],
  folderId: string,
  currentPath: Folder[] = [],
): Folder[] | null {
  for (const item of items) {
    if (item.type !== 'folder') continue;

    const nextPath:Folder[] = [...currentPath, item];

    if (item.id === folderId) {
      return nextPath;
    }

    const found:Folder[]|null = findFolderPath(item.children, folderId, nextPath);

    if (found) {
      return found;
    }
  }

  return null;
}