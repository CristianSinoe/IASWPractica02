interface StatusCardProps {
  label: string;
  status: 'connected' | 'offline';
  detail: string;
}

export function StatusCard({ label, status, detail }: StatusCardProps) {
  const statusText = status === 'connected' ? 'Conectado' : 'No disponible';

  return (
    <div className={`status-card status-card--${status}`}>
      <div>
        <p className="status-card__label">{label}</p>
        <strong className="status-card__value">{statusText}</strong>
      </div>
      <p className="status-card__detail">{detail}</p>
    </div>
  );
}
