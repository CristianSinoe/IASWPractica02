interface SampleDataTableProps {
  rows: Record<string, unknown>[];
}

export function SampleDataTable({ rows }: SampleDataTableProps) {
  if (!rows.length) {
    return <p className="empty-state">No hay filas de ejemplo disponibles.</p>;
  }

  const headers = Object.keys(rows[0]);

  return (
    <div className="table-wrapper">
      <table className="table">
        <thead>
          <tr>
            {headers.map((header) => (
              <th key={header}>{header}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, index) => (
            <tr key={`sample-row-${index}`}>
              {headers.map((header) => (
                <td key={`${index}-${header}`}>{String(row[header] ?? '-')}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
