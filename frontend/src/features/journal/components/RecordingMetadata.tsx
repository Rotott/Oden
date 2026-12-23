import { useState } from 'react';

interface RecordingMetadataProps {
  title?: string;
  folder?: string;
  onTitleChange?: (value: string) => void;
  onFolderChange?: (value: string) => void;
}

function RecordingMetadata({
  title,
  folder,
  onTitleChange,
  onFolderChange,
}: RecordingMetadataProps) {
  const [internalTitle, setInternalTitle] = useState('');
  const [internalFolder, setInternalFolder] = useState('unfiled');

  const currentTitle = title ?? internalTitle;
  const currentFolder = folder ?? internalFolder;

  return (
    <div className="recording-metadata">
      <div className="metadata-fields">
        <div className="form-group">
          <label htmlFor="title">Title</label>
          <input
            type="text"
            name="title"
            id="title"
            placeholder="Untitled recording"
            value={currentTitle}
            onChange={(e) => {
              setInternalTitle(e.target.value);
              onTitleChange?.(e.target.value);
            }}
          />
        </div>

        <div className="form-group">
          <label htmlFor="folder">Folder</label>
          <select
            name="folder"
            id="folder"
            value={currentFolder}
            onChange={(e) => {
              setInternalFolder(e.target.value);
              onFolderChange?.(e.target.value);
            }}
          >
            <option value="unfiled">Unfiled</option>
            <option value="folder1">Folder 1</option>
            <option value="folder2">Folder 2</option>
            <option value="folder3">Folder 3</option>
            <option value="folder4">Folder 4</option>
          </select>
        </div>
      </div>
    </div>
  );
}

export default RecordingMetadata;
