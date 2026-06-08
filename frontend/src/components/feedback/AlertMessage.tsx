interface AlertMessageProps {
  tone?: 'info' | 'success' | 'error';
  message: string;
}

export function AlertMessage({ tone = 'info', message }: AlertMessageProps) {
  return <div className={`alert alert--${tone}`}>{message}</div>;
}
