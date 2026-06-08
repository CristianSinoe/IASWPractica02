interface LoadingSpinnerProps {
  label?: string;
}

export function LoadingSpinner({ label = 'Cargando información...' }: LoadingSpinnerProps) {
  return (
    <div className="loading-state" role="status" aria-live="polite">
      <span className="loading-state__spinner" />
      <span>{label}</span>
    </div>
  );
}
