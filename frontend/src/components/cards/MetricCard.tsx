interface MetricCardProps {
  label: string;
  value: string;
  tone?: 'default' | 'success' | 'danger';
}

export function MetricCard({ label, value, tone = 'default' }: MetricCardProps) {
  return (
    <div className={`metric-card metric-card--${tone}`}>
      <span className="metric-card__label">{label}</span>
      <strong className="metric-card__value">{value}</strong>
    </div>
  );
}
