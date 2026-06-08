import {
  CartesianGrid,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts';

import { formatNumber } from '../../utils/formatters';

interface PredictionChartProps {
  data: Array<{
    label: string;
    value: number;
  }>;
  unit: string;
}

export function PredictionChart({ data, unit }: PredictionChartProps) {
  return (
    <div className="chart-container">
      <ResponsiveContainer width="100%" height={320}>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" stroke="rgba(31, 45, 61, 0.12)" />
          <XAxis dataKey="label" tick={{ fill: '#3d4c60', fontSize: 12 }} minTickGap={24} />
          <YAxis
            tick={{ fill: '#3d4c60', fontSize: 12 }}
            tickFormatter={(value) => formatNumber(value)}
          />
          <Tooltip
            formatter={(value: number) => [`${formatNumber(value)} ${unit}`, 'Consumo estimado']}
            labelFormatter={(label) => `Fecha/hora: ${label}`}
          />
          <Line
            type="monotone"
            dataKey="value"
            stroke="#275dad"
            strokeWidth={3}
            dot={{ r: 3 }}
            activeDot={{ r: 5 }}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
