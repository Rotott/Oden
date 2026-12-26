import type { Entry } from '../types/fileExplorer';

type Props = {
  entry: Entry;
  expanded: boolean;
  onClose: () => void;
  onToggleExpanded: () => void;
};

function EntryPanel({
  entry,
  expanded,
  onClose,
  onToggleExpanded,
}: Props) {
  return (
    <section
      className={`entry-panel ${expanded ? 'entry-panel-expanded' : ''}`}
      aria-label={`Journal entry: ${entry.name}`}
    >
      <header className="entry-panel-header">
        <h2>{entry.name}</h2>

        <div className="entry-panel-actions">
          <button
            type="button"
            onClick={onToggleExpanded}
            aria-label={expanded ? 'Collapse entry panel' : 'Expand entry panel'}
            title={expanded ? 'Collapse' : 'Expand'}
          >
            {expanded ? '↙' : '↗'}
          </button>
          /*todo look into whether to keep, change or remove icons */

          <button
            type="button"
            onClick={onClose}
            aria-label="Close entry panel"
            title="Close"
          >
            ×
          </button>
        </div>
      </header>

      <div className="entry-panel-content">
        <p className="entry-panel-placeholder">
          Entry details and content will be displayed here.
        </p>
      </div>
    </section>
  );
}

export default EntryPanel;
