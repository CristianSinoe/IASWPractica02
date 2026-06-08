interface KeyValueTableProps {
  rows: Array<{
    label: string;
    value: string;
  }>;
}

export function KeyValueTable({ rows }: KeyValueTableProps) {
  return (
    <div className="table-wrapper">
      <table className="table">
        <tbody>
          {rows.map((row) => (
            <tr key={row.label}>
              <th>{row.label}</th>
              <td>{row.value}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
