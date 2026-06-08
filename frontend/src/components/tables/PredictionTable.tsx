import { formatNumber } from '../../utils/formatters';

interface PredictionTableProps {
  rows: Array<{
    timestamp: string;
    label: string;
    value: number;
  }>;
  unit: string;
}

export function PredictionTable({ rows, unit }: PredictionTableProps) {
  return (
    <div className="table-wrapper">
      <table className="table">
        <thead>
          <tr>
            <th>Fecha/hora</th>
            <th>Consumo estimado</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.timestamp}>
              <td>{row.label}</td>
              <td>
                {formatNumber(row.value)} {unit}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
