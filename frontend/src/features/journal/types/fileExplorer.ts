export type Entry = {
  id: string;
  type: 'entry';
  name: string;
};

export type Folder = {
  id: string;
  type: 'folder';
  name: string;
  children: Item[];
};

export type Item = Entry | Folder;
